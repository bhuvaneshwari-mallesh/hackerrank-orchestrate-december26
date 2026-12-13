"""Read-only dataset access with the as_of cutoff applied in one place.

Cutoff rule (locked): a report counts only if reported_on <= as_of. A row whose
settles_on is set carries a NULL count by construction, so it is reported as
status "pending" with value null -- never as zero."""
from __future__ import annotations

import csv
import re
import sqlite3
import threading
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from .config import DATASET_DIR

PENDING = "pending"
CONFIRMED = "confirmed"
UNAVAILABLE = "unavailable"


def _connect(name: str) -> sqlite3.Connection:
    path = DATASET_DIR / name
    conn = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


@dataclass(frozen=True)
class MetricValue:
    value: float | None
    status: str
    source_id: str | None = None

    def as_json(self, name: str, unit: str) -> dict[str, Any]:
        return {"name": name, "value": self.value, "unit": unit, "status": self.status}


class Dataset:
    """Read-only view of the dataset, usable from several threads.

    sqlite3 connections are bound to the thread that opened them, so each
    thread gets its own set, opened on that thread's first query. The requests
    and briefs are parsed once and never mutated afterwards, so they are
    shared as they are.
    """

    _DB_FILES = {
        "ads": "ads.sqlite",
        "scopes": "case_scopes.sqlite",
        "delivery": "delivery_report.sqlite",
        "outcomes": "outcome_reports.sqlite",
        "secondary": "secondary_reports.sqlite",
        "limits": "ad_limits.sqlite",
        "ab": "ab_tests.sqlite",
        "video": "video_segment_metrics.sqlite",
    }

    def __init__(self) -> None:
        self._local = threading.local()
        self.requests = self._load_requests()
        self.briefs = self._load_briefs()

    @property
    def db(self) -> dict[str, sqlite3.Connection]:
        conns = getattr(self._local, "conns", None)
        if conns is None:
            conns = {k: _connect(v) for k, v in self._DB_FILES.items()}
            self._local.conns = conns
        return conns

    # ---------- requests & briefs ----------

    def _load_requests(self) -> dict[str, dict[str, Any]]:
        out: dict[str, dict[str, Any]] = {}
        for src in ("marketing_requests.csv", "sample_marketing_requests.csv"):
            p = DATASET_DIR / src
            if not p.exists():
                continue
            with p.open(encoding="utf-8") as fh:
                for row in csv.DictReader(fh):
                    rec = dict(row)
                    rec["budget_usd"] = _num(rec.get("budget_usd"))
                    rec["outcome_value_usd"] = _num(rec.get("outcome_value_usd"))
                    rec["incentive_cost_usd"] = _num(rec.get("incentive_cost_usd"))
                    rec["secondary_limit_pct"] = _num(rec.get("secondary_limit_pct"))
                    rec["_source"] = src
                    out.setdefault(rec["case_id"], rec)
        return out

    def _load_briefs(self) -> dict[str, dict[str, Any]]:
        briefs: dict[str, dict[str, Any]] = {}
        for path in sorted((DATASET_DIR / "campaign_briefs").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            m = re.search(r"\*\*Campaign ID\*\*\s*`([^`]+)`", text)
            if m:
                briefs[m.group(1)] = {"campaign_id": m.group(1), "brief_file": path.name, "text": text}
        return briefs

    def request(self, case_id: str) -> dict[str, Any]:
        try:
            return self.requests[case_id]
        except KeyError:
            raise KeyError(f"unknown case_id {case_id!r}") from None

    def ordered_case_ids(self, source: str = "marketing_requests.csv") -> list[str]:
        with (DATASET_DIR / source).open(encoding="utf-8") as fh:
            return [r["case_id"] for r in csv.DictReader(fh)]

    # ---------- scopes ----------

    def scopes(self, case_id: str, eligible_only: bool = True) -> list[dict[str, Any]]:
        q = "SELECT * FROM case_scopes WHERE case_id = ?"
        if eligible_only:
            q += " AND eligible = 1"
        return [dict(r) for r in self.db["scopes"].execute(q + " ORDER BY scope_id", (case_id,))]

    def scope(self, scope_id: str) -> dict[str, Any] | None:
        r = self.db["scopes"].execute(
            "SELECT * FROM case_scopes WHERE scope_id = ?", (scope_id,)
        ).fetchone()
        return dict(r) if r else None

    def peer_scopes(self) -> list[dict[str, Any]]:
        """case_id IS NULL => peer/benchmark scope. Never an allocation target."""
        return [dict(r) for r in self.db["scopes"].execute(
            "SELECT * FROM case_scopes WHERE case_id IS NULL ORDER BY scope_id")]

    # ---------- deliveries ----------

    def deliveries(self, scope_ids: list[str], as_of: str | None = None) -> list[dict[str, Any]]:
        if not scope_ids:
            return []
        q = ("SELECT * FROM delivery_report WHERE scope_id IN (%s)"
             % ",".join("?" * len(scope_ids)))
        args = list(scope_ids)
        if as_of:
            q += " AND delivery_date <= ?"
            args.append(as_of)
        return [dict(r) for r in self.db["delivery"].execute(q + " ORDER BY delivery_id", args)]

    def delivery(self, delivery_id: str) -> dict[str, Any] | None:
        r = self.db["delivery"].execute(
            "SELECT * FROM delivery_report WHERE delivery_id = ?", (delivery_id,)
        ).fetchone()
        return dict(r) if r else None

    # ---------- ads ----------

    def ad(self, ad_id: str) -> dict[str, Any] | None:
        r = self.db["ads"].execute("SELECT * FROM ads WHERE ad_id = ?", (ad_id,)).fetchone()
        return dict(r) if r else None

    def campaign_ads(self, campaign_id: str, ad_source: str | None = None) -> list[dict[str, Any]]:
        q = "SELECT * FROM ads WHERE campaign_id = ?"
        args: list[Any] = [campaign_id]
        if ad_source:
            q += " AND ad_source = ?"
            args.append(ad_source)
        return [dict(r) for r in self.db["ads"].execute(q + " ORDER BY ad_id", args)]

    # ---------- reports, cutoff applied ----------

    def outcome_rows(self, delivery_id: str, as_of: str) -> list[dict[str, Any]]:
        return [dict(r) for r in self.db["outcomes"].execute(
            "SELECT * FROM outcome_reports WHERE delivery_id = ? AND reported_on <= ?"
            " ORDER BY event, reported_on", (delivery_id, as_of))]

    def outcome_count(self, delivery_id: str, event: str, as_of: str) -> MetricValue:
        rows = [r for r in self.outcome_rows(delivery_id, as_of) if r["event"] == event]
        if not rows:
            return MetricValue(None, UNAVAILABLE)
        latest = max(rows, key=lambda r: r["reported_on"])
        if latest["count"] is None:
            return MetricValue(None, PENDING, latest["report_id"])
        return MetricValue(float(latest["count"]), CONFIRMED, latest["report_id"])

    def secondary_rate(self, delivery_id: str, metric: str, as_of: str) -> tuple[MetricValue, dict[str, Any] | None]:
        rows = [dict(r) for r in self.db["secondary"].execute(
            "SELECT * FROM secondary_reports WHERE delivery_id = ? AND metric = ?"
            " AND reported_on <= ? ORDER BY reported_on", (delivery_id, metric, as_of))]
        if not rows:
            return MetricValue(None, UNAVAILABLE), None
        # A row carrying settles_on has a NULL count by schema: it is a
        # placeholder for a measurement still to land, not a retraction of one
        # already reported. Taking simply the newest row would let such a
        # placeholder erase a complete measurement made before it, so the most
        # recent row that actually carries a figure is the confirmed value, and
        # a later placeholder is surfaced as a pending revision instead.
        # Where no row carries a figure, the metric is pending as before, which
        # is what keeps an unsettled placement unfundable.
        usable = [r for r in rows
                  if r["numerator"] is not None and r["denominator"]]
        latest = max(rows, key=lambda r: r["reported_on"])
        if not usable:
            if latest["numerator"] is None:
                return MetricValue(None, PENDING, latest["report_id"]), latest
            return MetricValue(None, UNAVAILABLE, latest["report_id"]), latest
        best = max(usable, key=lambda r: r["reported_on"])
        revision = [r for r in rows
                    if r["numerator"] is None and r.get("settles_on")
                    and r["reported_on"] > best["reported_on"]]
        last_confirmed = round(best["numerator"] / best["denominator"] * 100, 2)
        if revision:
            # The newest report for this metric is an unsettled placeholder.
            # The status follows the LATEST report, because a client asking
            # "is this settled?" means the current one -- case_189 states it
            # outright: "If the latest audit is pending, defer that ad and use
            # the settled eligible alternative if available." Reporting
            # confirmed here would let a placement be funded on a figure the
            # publisher is still re-cutting. The last complete measurement is
            # carried alongside so nothing is thrown away and the rationale
            # can say what was known before the revision opened.
            nxt = min(revision, key=lambda r: r["reported_on"])
            row = dict(nxt)
            row["last_confirmed_value"] = last_confirmed
            row["last_confirmed_report_id"] = best["report_id"]
            row["last_confirmed_reported_on"] = best["reported_on"]
            row["revision_pending"] = True
            return MetricValue(None, PENDING, nxt["report_id"]), row
        return MetricValue(last_confirmed, CONFIRMED, best["report_id"]), dict(best)

    def ad_limit(self, scope_id: str, ad_id: str, as_of: str) -> dict[str, Any] | None:
        rows = [dict(r) for r in self.db["limits"].execute(
            "SELECT * FROM ad_limits WHERE scope_id = ? AND ad_id = ?"
            " AND effective_on <= ? AND reported_on <= ? ORDER BY effective_on, limit_id",
            (scope_id, ad_id, as_of, as_of))]
        return max(rows, key=lambda r: (r["effective_on"], r["limit_id"])) if rows else None

    def ab_rows(self, delivery_ids: list[str], as_of: str) -> list[dict[str, Any]]:
        if not delivery_ids:
            return []
        q = ("SELECT * FROM ab_tests WHERE delivery_id IN (%s) AND reported_on <= ?"
             % ",".join("?" * len(delivery_ids)))
        return [dict(r) for r in self.db["ab"].execute(q, [*delivery_ids, as_of])]

    def comparison_rows(self, comparison_id: str, as_of: str) -> list[dict[str, Any]]:
        return [dict(r) for r in self.db["ab"].execute(
            "SELECT * FROM ab_tests WHERE comparison_id = ? AND reported_on <= ?"
            " ORDER BY arm_id, delivery_id", (comparison_id, as_of))]

    def video_segments(self, delivery_id: str, as_of: str) -> list[dict[str, Any]]:
        return [dict(r) for r in self.db["video"].execute(
            "SELECT * FROM video_segment_metrics WHERE delivery_id = ? AND reported_on <= ?"
            " ORDER BY segment_start_ms", (delivery_id, as_of))]


def _num(v: Any) -> float | None:
    if v is None:
        return None
    s = str(v).strip()
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


@lru_cache(maxsize=1)
def dataset() -> Dataset:
    return Dataset()
