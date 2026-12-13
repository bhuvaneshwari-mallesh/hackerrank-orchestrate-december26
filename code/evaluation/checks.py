"""Deterministic checks for one case's output row.

These recompute every figure from raw SQL rather than calling the agent's own
tools. That is deliberate: an evaluator that reuses `agent.tools.get_metrics`
would agree with the agent whenever that function is wrong, and certify its
own bugs. The only shared code is the sqlite connection.

Each check returns Findings. A finding has an axis (evidence, reasoning or
decision) and a severity:
  fail  - the output contradicts the data or breaks a stated constraint
  warn  - defensible but worth a human look
  note  - informational, affects no verdict
An axis passes when it has no fail.
"""
from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

CENTS = 0.01


def _dataset_dir() -> Path:
    """Find dataset/ by walking up, rather than counting directory levels.

    Worked out here rather than imported from the agent: this module is meant
    to stand alone, so that a mistake in the agent's own path handling cannot
    quietly redirect the evaluator to the same wrong place. The reason for
    searching at all is that code.zip ships the contents of code/ at its root,
    so this file sits one level shallower once extracted than it does in the
    checkout, and a fixed parent index is right in only one of the two.
    """
    import os

    env = os.environ.get("ORCHESTRATE_ROOT")
    if env:
        return Path(env).expanduser().resolve() / "dataset"
    here = Path(__file__).resolve()
    for base in (*here.parents, Path.cwd().resolve(),
                 *Path.cwd().resolve().parents):
        if (base / "dataset").is_dir():
            return base / "dataset"
    return (here.parents[2] if len(here.parents) > 2
            else here.parent) / "dataset"


DATASET = _dataset_dir()
REPO_ROOT = DATASET.parent

AXES = ("evidence", "reasoning", "decision")


@dataclass
class Finding:
    axis: str
    severity: str
    code: str
    message: str


@dataclass
class CaseVerdict:
    case_id: str
    findings: list[Finding] = field(default_factory=list)
    facts: dict[str, Any] = field(default_factory=dict)

    def add(self, axis: str, severity: str, code: str, message: str) -> None:
        self.findings.append(Finding(axis, severity, code, message))

    def axis_verdict(self, axis: str) -> str:
        sev = {f.severity for f in self.findings if f.axis == axis}
        if "fail" in sev:
            return "fail"
        return "warn" if "warn" in sev else "pass"

    @property
    def verdict(self) -> str:
        if any(self.axis_verdict(a) == "fail" for a in AXES):
            return "fail"
        if any(self.axis_verdict(a) == "warn" for a in AXES):
            return "warn"
        return "pass"


def _conn(name: str) -> sqlite3.Connection:
    c = sqlite3.connect(f"file:{(DATASET / name).as_posix()}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    return c


class EvalData:
    """Independent read-only view, opened per thread by the caller."""

    def __init__(self) -> None:
        self.scopes = _conn("case_scopes.sqlite")
        self.delivery = _conn("delivery_report.sqlite")
        self.outcomes = _conn("outcome_reports.sqlite")
        self.secondary = _conn("secondary_reports.sqlite")
        self.limits = _conn("ad_limits.sqlite")
        self.ab = _conn("ab_tests.sqlite")
        self.video = _conn("video_segment_metrics.sqlite")
        self.ads = _conn("ads.sqlite")

    # ---- raw reads, recomputed here rather than taken from the agent ----

    def case_scopes(self, case_id: str) -> list[dict]:
        return [dict(r) for r in self.scopes.execute(
            "SELECT * FROM case_scopes WHERE case_id = ?", (case_id,))]

    def deliveries_for(self, scope_ids: list[str]) -> list[dict]:
        if not scope_ids:
            return []
        q = ("SELECT * FROM delivery_report WHERE scope_id IN (%s)"
             % ",".join("?" * len(scope_ids)))
        return [dict(r) for r in self.delivery.execute(q, scope_ids)]

    def outcome_count(self, delivery_id: str, event: str, as_of: str):
        """Returns (count, status, report_id). A row whose settles_on is set
        carries no count by schema, so it reads as pending, never as zero."""
        rows = [dict(r) for r in self.outcomes.execute(
            "SELECT * FROM outcome_reports WHERE delivery_id = ? AND event = ?",
            (delivery_id, event))]
        if not rows:
            return None, "unavailable", None
        settled = [r for r in rows if r["reported_on"] and r["reported_on"] <= as_of
                   and r["count"] is not None]
        if settled:
            best = max(settled, key=lambda r: r["reported_on"])
            return best["count"], "confirmed", best["report_id"]
        pending = [r for r in rows if r.get("settles_on")]
        if pending:
            return None, "pending", pending[0]["report_id"]
        return None, "unavailable", rows[0]["report_id"]

    def secondary_rate(self, delivery_id: str, metric: str, as_of: str):
        rows = [dict(r) for r in self.secondary.execute(
            "SELECT * FROM secondary_reports WHERE delivery_id = ? AND metric = ?",
            (delivery_id, metric))]
        self.last_fraction = None
        self.revision_pending = False
        if not rows:
            return None, "unavailable", None
        usable = [r for r in rows
                  if r["reported_on"] and r["reported_on"] <= as_of
                  and r["numerator"] is not None and r["denominator"]]
        if usable:
            best = max(usable, key=lambda r: r["reported_on"])
            # A later numerator-less row means the publisher has re-opened the
            # measurement, so the latest audit is pending even though an
            # earlier one completed. Some questions turn on exactly that
            # ("if the latest audit is pending, defer that ad"), so reading it
            # as confirmed would have the evaluator contradict a plan that
            # followed the client's own instruction.
            later_pending = [r for r in rows
                             if r["numerator"] is None and r.get("settles_on")
                             and r["reported_on"] > best["reported_on"]
                             and r["reported_on"] <= as_of]
            if later_pending:
                self.last_fraction = None
                self.revision_pending = True
                nxt = min(later_pending, key=lambda r: r["reported_on"])
                return None, "pending", nxt["report_id"]
            rate = round(100.0 * best["numerator"] / best["denominator"], 2)
            self.last_fraction = (float(best["numerator"]),
                                  float(best["denominator"]))
            return rate, "confirmed", best["report_id"]
        self.last_fraction = None
        if any(r.get("settles_on") for r in rows):
            nxt = next(r for r in rows if r.get("settles_on"))
            return None, "pending", nxt["report_id"]
        zero_denom = [r for r in rows if r["denominator"] in (0, None)]
        if zero_denom:
            return None, "unavailable", zero_denom[0]["report_id"]
        return None, "unavailable", rows[0]["report_id"]

    def ad_limit(self, scope_id: str, ad_id: str, as_of: str) -> dict | None:
        rows = [dict(r) for r in self.limits.execute(
            "SELECT * FROM ad_limits WHERE scope_id = ? AND ad_id = ?",
            (scope_id, ad_id))]
        usable = [r for r in rows
                  if (not r["reported_on"] or r["reported_on"] <= as_of)
                  and (not r["effective_on"] or r["effective_on"] <= as_of)]
        if not usable:
            return None
        return max(usable, key=lambda r: (r["effective_on"] or "",
                                          r["reported_on"] or ""))

    def comparison_ids_for(self, delivery_ids: list[str], as_of: str) -> set[str]:
        if not delivery_ids:
            return set()
        q = ("SELECT DISTINCT comparison_id FROM ab_tests WHERE delivery_id IN (%s)"
             " AND reported_on <= ?" % ",".join("?" * len(delivery_ids)))
        return {r[0] for r in self.ab.execute(q, [*delivery_ids, as_of])}

    def known_source_ids(self, delivery_ids: list[str], scope_ids: list[str],
                         ad_ids: list[str], as_of: str,
                         case_id: str | None = None) -> set[str]:
        """Every source id the agent could legitimately cite for this case.

        Used to catch a citation that names nothing real, which is the way a
        fabricated reference shows up in evidence_refs_json. Calibrated against
        the 37 published worked plans, which cite the request itself, ad limits,
        video segment reports and peer rows, so all of those count as
        resolvable.
        """
        out: set[str] = set(delivery_ids) | set(scope_ids) | set(ad_ids)
        if case_id:
            out.add(case_id)
        # Peer rows carry no case_id and exist for benchmarking; citing one is
        # legitimate, so they resolve even though they can never be funded.
        out |= {r[0] for r in self.scopes.execute(
            "SELECT scope_id FROM case_scopes WHERE case_id IS NULL")}
        out |= {r[0] for r in self.ads.execute("SELECT ad_id FROM ads")}
        if delivery_ids:
            marks = ",".join("?" * len(delivery_ids))
            out |= {r[0] for r in self.outcomes.execute(
                f"SELECT report_id FROM outcome_reports "
                f"WHERE delivery_id IN ({marks}) AND reported_on <= ?",
                [*delivery_ids, as_of])}
            out |= {r[0] for r in self.secondary.execute(
                f"SELECT report_id FROM secondary_reports "
                f"WHERE delivery_id IN ({marks}) AND reported_on <= ?",
                [*delivery_ids, as_of])}
            out |= {r[0] for r in self.ab.execute(
                f"SELECT arm_id FROM ab_tests WHERE delivery_id IN ({marks})"
                " AND reported_on <= ?", [*delivery_ids, as_of])}
            out |= self.comparison_ids_for(delivery_ids, as_of)
        if scope_ids:
            marks = ",".join("?" * len(scope_ids))
            out |= {r[0] for r in self.limits.execute(
                f"SELECT limit_id FROM ad_limits WHERE scope_id IN ({marks})",
                scope_ids)}
        if ad_ids:
            marks = ",".join("?" * len(ad_ids))
            out |= {r[0] for r in self.ads.execute(
                f"SELECT media_path FROM ads WHERE ad_id IN ({marks})", ad_ids)
                if r[0]}
        # Video segment reports, plus the peer deliveries a benchmark cites.
        # Each table lives in its own file, so the peer scope ids are read
        # first and passed in rather than joined across databases.
        peer_scopes = [r[0] for r in self.scopes.execute(
            "SELECT scope_id FROM case_scopes WHERE case_id IS NULL")]
        peer_dels: list[str] = []
        if peer_scopes:
            marks = ",".join("?" * len(peer_scopes))
            peer_dels = [r[0] for r in self.delivery.execute(
                f"SELECT delivery_id FROM delivery_report "
                f"WHERE scope_id IN ({marks})", peer_scopes)]
        all_del = list(delivery_ids) + peer_dels
        if all_del:
            marks = ",".join("?" * len(all_del))
            out |= set(all_del)
            out |= {r[0] for r in self.video.execute(
                f"SELECT segment_report_id FROM video_segment_metrics "
                f"WHERE delivery_id IN ({marks}) AND reported_on <= ?",
                [*all_del, as_of])}
        return {o for o in out if o}


def _num(v: Any) -> float | None:
    try:
        return None if v in (None, "") else float(v)
    except (TypeError, ValueError):
        return None


def _primary_value(objective: str, spend: float | None, count: float | None,
                   unit: float | None, incentive: float | None) -> float | None:
    """Recomputed independently of the agent."""
    if objective == "max_confirmed_outcomes":
        return count
    if count is None:
        return None
    if objective == "net_value":
        if unit is None:
            return None
        return round(count * (unit - (incentive or 0.0)) - (spend or 0.0), 2)
    if not count:
        return None
    return round((spend or 0.0) / count, 2)


def evaluate_case(case_id: str, row: dict[str, Any], request: dict[str, Any],
                  data: EvalData, trace: dict[str, Any] | None = None
                  ) -> CaseVerdict:
    """Check one output row against the data, independently recomputed."""
    v = CaseVerdict(case_id=case_id)
    as_of = request["as_of"]
    objective = request["objective"]
    budget = _num(request["budget_usd"]) or 0.0
    metric = request["secondary_metric"]
    op = request["secondary_operator"]
    limit = _num(request["secondary_limit_pct"])
    event = request["success_event"]

    scopes = data.case_scopes(case_id)
    eligible = {s["scope_id"] for s in scopes if s["eligible"] == 1}
    by_scope = {s["scope_id"]: s for s in scopes}
    dels = data.deliveries_for([s["scope_id"] for s in scopes])
    del_ids = [d["delivery_id"] for d in dels]
    # Several delivery records can belong to one (ad, scope) pair. A dict
    # comprehension here would silently keep the last of them and then
    # disagree with any figure computed from the others, so the deliveries are
    # grouped and pooled below.
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for d in dels:
        grouped.setdefault((d["ad_id"], d["scope_id"]), []).append(d)
    pairs = {k: rows[0] for k, rows in grouped.items()}

    allocs = _load(row, "allocations_json")
    metrics = _load(row, "decision_metrics_json")
    refs = _load(row, "evidence_refs_json")
    creatives = _load(row, "creative_recommendations_json")
    comparisons = _load(row, "comparisons_json")
    unalloc = _num(row.get("unallocated_budget_usd"))

    v.facts.update(objective=objective, budget=budget, as_of=as_of,
                   eligible_scopes=len(eligible), candidates=len(pairs),
                   funded=len(allocs))

    # ---------------- recompute the truth for every candidate ----------------
    truth: dict[tuple[str, str], dict[str, Any]] = {}
    for (ad_id, scope_id), rows in grouped.items():
        counts, ostats, oreps = [], [], []
        fracs, sstats, sreps, rates = [], [], [], []
        for d in rows:
            c, ostat, orep = data.outcome_count(d["delivery_id"], event, as_of)
            counts.append(c); ostats.append(ostat); oreps.append(orep)
            r, sstat, srep = data.secondary_rate(d["delivery_id"], metric,
                                                 as_of)
            rates.append(r); sstats.append(sstat); sreps.append(srep)
            fracs.append(getattr(data, "last_fraction", None))

        # Totals, not an average of rates: a mean would weight a small
        # delivery equally with a large one.
        confirmed = [(c, d) for c, st, d in zip(counts, ostats, rows)
                     if st == "confirmed" and c is not None]
        if confirmed:
            count = sum(c for c, _ in confirmed)
            ostat = ("confirmed" if len(confirmed) == len(rows)
                     else "partial_window")
            spend = round(sum(_num(d["spend_usd"]) or 0.0
                              for _, d in confirmed), 2)
        else:
            count, ostat = None, (ostats[0] if ostats else "unavailable")
            spend = round(sum(_num(d["spend_usd"]) or 0.0 for d in rows), 2)

        if all(st == "confirmed" for st in sstats) and all(fracs):
            num = sum(f[0] for f in fracs)
            den = sum(f[1] for f in fracs)
            rate = round(100.0 * num / den, 2) if den else None
            sstat = "confirmed"
        else:
            rate = rates[0] if len(rows) == 1 else None
            sstat = sstats[0] if sstats else "unavailable"
        meets = None
        if rate is not None and limit is not None:
            meets = rate <= limit + 1e-9 if op == "<=" else rate >= limit - 1e-9
        # A pooled rate that passes can still hide a delivery that failed.
        any_fail = any(
            r is not None and limit is not None and st == "confirmed"
            and not (r <= limit + 1e-9 if op == "<=" else r >= limit - 1e-9)
            for r, st in zip(rates, sstats))

        truth[(ad_id, scope_id)] = {
            "delivery_id": rows[0]["delivery_id"],
            "delivery_ids": [d["delivery_id"] for d in rows],
            "delivery_count": len(rows),
            "spend": spend, "spend_all": round(
                sum(_num(d["spend_usd"]) or 0.0 for d in rows), 2),
            "count": count, "outcome_status": ostat,
            "outcome_report": next((x for x in oreps if x), None),
            "rate": rate, "secondary_status": sstat,
            "secondary_report": next((x for x in sreps if x), None),
            "meets_limit": meets, "any_delivery_fails_limit": any_fail,
            "per_delivery_rates": rates,
            "scope_cap": _num(by_scope[scope_id].get("max_spend_usd")),
            "ad_limit_cap": _num((data.ad_limit(scope_id, ad_id, as_of)
                                  or {}).get("max_spend_usd")),
            "allocatable_cap": _allocatable(
                _num(by_scope[scope_id].get("max_spend_usd")),
                _num((data.ad_limit(scope_id, ad_id, as_of)
                      or {}).get("max_spend_usd"))),
            "eligible": scope_id in eligible,
        }

    _check_evidence(v, row, request, data, truth, eligible, del_ids,
                    pairs, metrics, refs, trace)
    _check_reasoning(v, request, truth, metrics, creatives, comparisons,
                     refs, data, del_ids, objective)
    _check_decision(v, request, truth, allocs, unalloc, budget, eligible,
                    data, as_of, objective, metrics)
    return v


def _allocatable(scope_cap: float | None,
                 limit_cap: float | None) -> float | None:
    """The binding cap: min of those that exist, None when neither does."""
    caps = [c for c in (scope_cap, limit_cap) if c is not None]
    return min(caps) if caps else None


def _load(row: dict[str, Any], key: str) -> list[dict[str, Any]]:
    raw = row.get(key)
    if isinstance(raw, list):
        return raw
    if not raw:
        return []
    try:
        val = json.loads(raw)
    except (TypeError, json.JSONDecodeError):
        return []
    if not isinstance(val, list):
        return []
    # Entries are normalised to objects here, once, so every check below can
    # assume a mapping. A bare id string is read as that id with no stated
    # claim, which is what it is -- the evaluator reports the output's shape
    # rather than crashing on it.
    out: list[dict[str, Any]] = []
    for item in val:
        if isinstance(item, dict):
            out.append(item)
        elif isinstance(item, str):
            out.append({"source_id": item, "_was_bare_string": True})
    return out


# --------------------------------- evidence ---------------------------------

def _check_evidence(v, row, request, data, truth, eligible, del_ids,
                    pairs, metrics, refs, trace) -> None:
    case_id = request["case_id"]
    as_of = request["as_of"]

    reported = {(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id"))
                for m in metrics}
    if not metrics:
        v.add("evidence", "fail", "no_metrics_reported",
              "decision_metrics_json is empty, so no evidence was reported for "
              "any candidate")
    missing = {k for k in truth if truth[k]["eligible"]} - reported
    if missing and metrics:
        v.add("evidence", "warn", "candidates_not_evaluated",
              f"{len(missing)} eligible candidate(s) absent from "
              f"decision_metrics_json: {sorted(missing)[:4]}; a candidate that "
              "was never evaluated cannot have been ranked")

    foreign = reported - set(truth) - {(None, None)}
    if foreign:
        v.add("evidence", "fail", "evidence_outside_case",
              f"reported metrics for pair(s) with no delivery in this case's "
              f"scopes: {sorted(foreign)[:4]}")

    for m in metrics:
        sid = (m.get("scope") or {}).get("scope_id")
        if sid and sid not in {s["scope_id"] for s in data.case_scopes(case_id)}:
            v.add("evidence", "fail", "scope_not_in_case",
                  f"{sid} does not belong to {case_id}")

    # A citation that names nothing real is how a fabricated reference looks.
    ad_ids = sorted({a for a, _ in pairs})
    scope_ids = sorted({s["scope_id"] for s in data.case_scopes(case_id)})
    known = data.known_source_ids(del_ids, scope_ids, ad_ids, as_of,
                                  case_id=case_id)
    # An entry may be an object or, as this agent sometimes emitted, a bare id
    # string. The evaluator reads both rather than crashing on the shape: its
    # job is to report what the output says, not to require a shape of it.
    cited = []
    for r in refs:
        if isinstance(r, str):
            cited.append(r)
            continue
        if not isinstance(r, dict):
            continue
        for key in ("source_id", "id", "report_id", "reference", "source"):
            if isinstance(r.get(key), str):
                cited.append(r[key])
                break
    unknown = [c for c in cited
               if c not in known and not any(k in c for k in known)]
    if unknown:
        v.add("evidence", "warn", "citation_not_resolvable",
              f"{len(unknown)} evidence_refs entr(ies) name no source this case "
              f"can reach: {unknown[:3]}")
    if not refs:
        v.add("evidence", "warn", "no_evidence_refs",
              "evidence_refs_json is empty, so no claim is traceable to a record")

    # Did it read the brief and sweep the candidates? Only checkable with a trace.
    if trace:
        names = [c.get("name") for c in trace.get("tool_calls") or []]
        if "get_brief" not in names:
            v.add("evidence", "warn", "brief_not_retrieved",
                  "the campaign brief was never retrieved")
        if not {"get_all_metrics", "get_metrics"} & set(names):
            v.add("evidence", "fail", "metrics_never_retrieved",
                  "no metric tool was called for this case")
        for c in trace.get("tool_calls") or []:
            res = c.get("result")
            if isinstance(res, dict) and res.get("error"):
                v.add("evidence", "note", "tool_error",
                      f"{c.get('name')} returned an error: "
                      f"{str(res.get('error'))[:90]}")


# --------------------------------- reasoning --------------------------------

def _check_reasoning(v, request, truth, metrics, creatives, comparisons,
                     refs, data, del_ids, objective) -> None:
    as_of = request["as_of"]
    unit_col = _num(request["outcome_value_usd"])
    inc_col = _num(request["incentive_cost_usd"])

    for m in metrics:
        key = (m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id"))
        t = truth.get(key)
        if not t:
            continue
        prim = m.get("primary") or {}
        sec = m.get("secondary") or {}

        if prim.get("name") and prim["name"] != objective:
            v.add("reasoning", "warn", "primary_misnamed",
                  f"{key}: primary is '{prim.get('name')}' but the request's "
                  f"objective is '{objective}'")

        # Secondary rate and limit verdict are fully determined by the data.
        got_rate, exp_rate = _num(sec.get("value")), t["rate"]
        if exp_rate is None and got_rate is not None:
            v.add("reasoning", "fail", "secondary_invented",
                  f"{key}: reported a secondary rate of {got_rate} where no "
                  f"usable report exists at {as_of}")
        elif exp_rate is not None and got_rate is not None and \
                abs(got_rate - exp_rate) > 0.05:
            v.add("reasoning", "fail", "secondary_mismatch",
                  f"{key}: reported secondary {got_rate}, recomputed "
                  f"{exp_rate} from {t['secondary_report']}")
        if "meets_limit" in sec and sec["meets_limit"] != t["meets_limit"]:
            v.add("reasoning", "fail", "meets_limit_mismatch",
                  f"{key}: reported meets_limit={sec['meets_limit']}, "
                  f"recomputed {t['meets_limit']}")
        if sec.get("status") and t["secondary_status"] and \
                sec["status"] != t["secondary_status"]:
            v.add("reasoning", "warn", "secondary_status_mismatch",
                  f"{key}: secondary status '{sec['status']}' vs recomputed "
                  f"'{t['secondary_status']}'")

        # Primary: recompute. net_value may legitimately use a unit value the
        # question states in prose, so only flag it when no unit value can
        # explain the figure.
        got = _num(prim.get("value"))
        exp = _primary_value(objective, t["spend"], t["count"], unit_col, inc_col)
        if got is None and exp is not None and objective != "net_value":
            v.add("reasoning", "warn", "primary_missing",
                  f"{key}: primary value is null but {exp} is computable")
        elif got is not None and exp is not None and abs(got - exp) > 0.05:
            if objective == "net_value":
                implied = _implied_unit_value(got, t)
                if implied is None:
                    v.add("reasoning", "fail", "net_value_unexplained",
                          f"{key}: reported {got}, and no unit value explains it "
                          f"from {t['count']} outcomes on spend {t['spend']}")
                else:
                    v.add("reasoning", "note", "net_value_uses_stated_unit",
                          f"{key}: {got} implies a unit value of about "
                          f"{implied}, which must come from the question's own "
                          f"terms (the request column says {unit_col})")
            else:
                v.add("reasoning", "fail", "primary_mismatch",
                      f"{key}: reported {got}, recomputed {exp} from spend "
                      f"{t['spend']} and {t['count']} outcomes "
                      f"({t['outcome_report']})")

        if _num(m.get("spend_usd")) is not None and t["spend"] is not None and \
                abs(_num(m.get("spend_usd")) - t["spend"]) > CENTS:
            v.add("reasoning", "fail", "spend_mismatch",
                  f"{key}: reported spend {m.get('spend_usd')}, actual "
                  f"{t['spend']}")

    # A comparison claim must name a comparison this case can actually see.
    # A proposed test has no data by definition; only an entry presented as
    # observed must name a comparison this case can actually see. The published
    # worked plans use status "proposed" for future tests, so treating those as
    # missing evidence would flag the official answers.
    real = data.comparison_ids_for(del_ids, as_of)
    for c in comparisons:
        status = str(c.get("status") or "").strip().lower()
        proposed = status in ("proposed", "planned", "recommended", "suggested")
        cid = c.get("comparison_id") or c.get("id")
        if proposed:
            if not any(str(c.get(k) or "").strip()
                       for k in ("decision_rule", "arms", "varied",
                                 "held_fixed", "proposed_change")):
                v.add("reasoning", "warn", "proposed_test_underspecified",
                      "a proposed comparison names neither its arms nor what "
                      "it varies nor a decision rule")
            continue
        if isinstance(cid, str) and cid not in real:
            v.add("reasoning", "fail", "comparison_not_available",
                  f"cites comparison '{cid}' as observed, which is not reported "
                  f"for this case at {as_of} (available: "
                  f"{sorted(real) or 'none'})")

    # A creative claim should point at something, not float free.
    for c in creatives:
        has_ref = any(isinstance(c.get(k), str) and c[k].strip()
                      for k in ("reference", "evidence", "source_id", "basis"))
        if not has_ref:
            # The published format carries no citation field, so this is a
            # note: it says the claim is not machine-traceable, not that it
            # is wrong. The judge reads the prose for whether it follows.
            v.add("reasoning", "note", "creative_claim_unreferenced",
                  f"creative recommendation for "
                  f"{c.get('ad_id') or c.get('ad_variant_id') or 'an ad'} "
                  "cites no timestamp, image detail or line of copy")


def _implied_unit_value(net: float, t: dict) -> float | None:
    """Back out the unit value a reported net_value implies, to tell a stated
    price apart from an arithmetic error."""
    if not t["count"]:
        return None
    implied = (net + (t["spend"] or 0.0)) / t["count"]
    return round(implied, 2) if 0 < implied < 10_000 else None


# --------------------------------- decision ---------------------------------

def _check_decision(v, request, truth, allocs, unalloc, budget, eligible,
                    data, as_of, objective, metrics) -> None:
    total = 0.0
    seen: set[tuple[str, str]] = set()
    per_scope: dict[str, float] = {}
    for a in allocs:
        ad_id = a.get("ad_variant_id")
        scope_id = (a.get("scope") or {}).get("scope_id")
        amt = _num(a.get("allocation_usd")) or 0.0
        total += amt
        key = (ad_id, scope_id)

        if key in seen:
            v.add("decision", "fail", "duplicate_allocation",
                  f"{key} funded more than once")
        seen.add(key)
        if amt <= 0:
            v.add("decision", "fail", "non_positive_allocation",
                  f"{key} funded {amt}")
        if scope_id not in eligible:
            v.add("decision", "fail", "ineligible_scope_funded",
                  f"{scope_id} is not an eligible scope for this case")
        t = truth.get(key)
        if t is None:
            v.add("decision", "fail", "no_evidence_for_funded_pair",
                  f"{key} has no delivery in this case's scopes")
            continue
        if t["meets_limit"] is False:
            v.add("decision", "fail", "funded_against_failed_limit",
                  f"{key} has a confirmed {request['secondary_metric']} of "
                  f"{t['rate']}% against a {request['secondary_operator']} "
                  f"{request['secondary_limit_pct']}% limit")
        if t["meets_limit"] is None:
            v.add("decision", "fail", "funded_on_unconfirmed_limit",
                  f"{key}: the secondary limit is not confirmed at {as_of} "
                  f"(status {t['secondary_status']}), so this spend is "
                  "unsupported")
        lim = data.ad_limit(scope_id, ad_id, as_of)
        caps = [c for c in (t["scope_cap"],
                            _num(lim.get("max_spend_usd")) if lim else None)
                if c is not None]
        if caps and amt > min(caps) + CENTS:
            v.add("decision", "fail", "over_cap",
                  f"{key} funded {amt} above its cap of {min(caps)}")
        if scope_id:
            per_scope[scope_id] = per_scope.get(scope_id, 0.0) + amt

    # A scope's max_spend_usd is the total room in that approved market, shared
    # by every ad funded there. Checking allocations one at a time passes a plan
    # that funds two ads in one market at the full cap each and so overspends
    # it. The published answers settle the reading: case_16 funds ad_69 at $30
    # and ad_70 at $45 in scope_93, exactly its $75 cap, and no sample row
    # exceeds a scope's figure. This check was written the same wrong way as
    # the agent's validator, which is why it certified 29 over-cap plans as
    # sound -- sharing a rule rather than code is enough to inherit a bug.
    for scope_id, spent in sorted(per_scope.items()):
        cap = None
        for (a_id, s_id), t in truth.items():
            if s_id == scope_id:
                cap = t["scope_cap"]
                break
        if cap is not None and spent > cap + CENTS:
            v.add("decision", "fail", "over_scope_cap",
                  f"allocations in {scope_id} total {round(spent, 2)} against "
                  f"a scope cap of {cap}, which is the market's total")

    if total > budget + CENTS:
        v.add("decision", "fail", "over_budget",
              f"allocations total {round(total, 2)} against a budget of {budget}")
    if unalloc is not None and abs(total + unalloc - budget) > CENTS:
        v.add("decision", "fail", "budget_does_not_reconcile",
              f"allocated {round(total, 2)} + unallocated {unalloc} != "
              f"budget {budget}")

    # Ranking: propose_plan enforces legality, not quality, so this is the only
    # automated check that the better of two fundable options was chosen.
    _check_ranking(v, objective, truth, allocs, metrics, budget)

    if not allocs:
        fundable = [k for k, t in truth.items()
                    if t["eligible"] and t["meets_limit"] is True]
        if fundable:
            # Some questions commit the budget elsewhere or ask only for a
            # recommendation, which the structured columns cannot show, so the
            # judge decides whether this was right.
            v.add("decision", "note", "funded_nothing_despite_a_fundable_option",
                  f"nothing was funded although {sorted(fundable)[:3]} pass the "
                  "secondary limit on confirmed evidence; check whether the "
                  "question commits the budget elsewhere or asks only for a "
                  "recommendation")
        else:
            v.add("decision", "note", "nothing_fundable",
                  "no candidate passes the secondary limit on confirmed "
                  "evidence, so leaving the budget unallocated is correct")


def _check_ranking(v, objective, truth, allocs, metrics, budget) -> None:
    """Was a funded candidate beaten by one left unfunded?

    Only raised when the comparison is unambiguous: both pass the limit on
    confirmed evidence, the loser could have been afforded, and the gap is
    real. The ranking basis is stated per question (some rank by value per
    dollar), so this warns rather than fails.
    """
    funded = {(a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"))
              for a in allocs}
    if not funded:
        return
    reported = {}
    for m in metrics:
        key = (m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id"))
        val = _num((m.get("primary") or {}).get("value"))
        if val is not None:
            reported[key] = val
    pool = {k: val for k, val in reported.items()
            if truth.get(k, {}).get("meets_limit") is True}

    # A candidate that could not have been funded is not evidence of a bad
    # ranking. Its own market's cap may already be spent by a better ad in
    # that same scope -- which is exactly what happens when a question says
    # to use the room in each approved market -- and the pairwise comparison
    # would otherwise flag the correct plan. Drop any unfunded candidate
    # whose scope has no room left once the funded allocations are counted.
    spent_in_scope: dict[str, float] = {}
    for a in allocs:
        s_id = (a.get("scope") or {}).get("scope_id")
        if s_id:
            spent_in_scope[s_id] = (spent_in_scope.get(s_id, 0.0)
                                    + (_num(a.get("allocation_usd")) or 0.0))
    blocked = set()
    for key in pool:
        if key in funded:
            continue
        _, s_id = key
        cap = truth.get(key, {}).get("scope_cap")
        if cap is not None and spent_in_scope.get(s_id, 0.0) >= cap - CENTS:
            blocked.add(key)
    for key in blocked:
        pool.pop(key, None)

    if len(pool) < 2:
        return
    better_is_higher = objective in ("net_value", "max_confirmed_outcomes")
    unfunded = {k: val for k, val in pool.items() if k not in funded}
    chosen = {k: val for k, val in pool.items() if k in funded}
    if not unfunded or not chosen:
        return
    def dominated(scores: dict) -> tuple | None:
        ch = {k: s for k, s in scores.items() if k in funded}
        un = {k: s for k, s in scores.items() if k not in funded}
        if not ch or not un:
            return None
        if better_is_higher:
            wc = min(ch.items(), key=lambda kv: kv[1])
            bl = max(un.items(), key=lambda kv: kv[1])
            return (wc, bl) if bl[1] > wc[1] * 1.001 else None
        wc = max(ch.items(), key=lambda kv: kv[1])
        bl = min(un.items(), key=lambda kv: kv[1])
        return (wc, bl) if bl[1] < wc[1] * 0.999 else None

    # Several questions rank by value per dollar of observed spend rather than
    # outright, so a choice that is best on either basis is not misranked.
    per_dollar = {}
    for k, val in pool.items():
        spend = truth.get(k, {}).get("spend")
        if spend:
            per_dollar[k] = val / spend
    outright = dominated(pool)
    relative = dominated(per_dollar) if len(per_dollar) >= 2 else None
    if outright and (relative or not per_dollar):
        worst_chosen, best_left = outright
        v.add("decision", "warn", "possibly_misranked",
              f"funded {worst_chosen[0]} at {worst_chosen[1]} while "
              f"{best_left[0]} at {best_left[1]} was left unfunded and also "
              f"passes the limit; check the ranking rule this question states "
              f"(it may rank per dollar rather than outright)")
