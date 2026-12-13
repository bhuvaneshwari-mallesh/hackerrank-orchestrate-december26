"""Entry point: generate output.csv for the scored requests.

    python code/main.py --profile dev  --limit 3      # smoke test on :free
    python code/main.py --profile prod                # the submitted full run

Resumes by case_id: rerunning after an interruption only solves what is
missing. output.csv is assembled from the saved per-case results, never
hand-edited."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agent.config import REPO_ROOT, load_settings
from agent.data import dataset
from agent.llm_client import OpenRouterClient
from agent.loop import CaseTrace, solve_case
from agent.runner import execute, run_paths, write_output_csv
from agent.usage_ledger import UsageLedger


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=["dev", "prod"], default="dev",
                    help="dev uses the :free slugs; prod uses the paid ones")
    ap.add_argument("--run-id", default=None, help="reuse an id to resume a run")
    ap.add_argument("--limit", type=int, default=None, help="first N cases only")
    ap.add_argument("--cases", default=None, help="comma-separated case_ids")
    ap.add_argument("--source", default="marketing_requests.csv",
                    help="use sample_marketing_requests.csv for sample runs")
    ap.add_argument("--out", default=str(REPO_ROOT / "output.csv"))
    ap.add_argument("--no-resume", action="store_true")
    ap.add_argument("--rebuild-csv", action="store_true",
                    help="assemble output.csv from every saved case of the "
                         "run, making no model calls; use after re-solving a "
                         "subset with --cases")
    ap.add_argument("--continue-on-error", action="store_true")
    ap.add_argument("--workers", type=int, default=1,
                    help="solve this many cases concurrently (default 1). "
                         "The rate-limit bucket is shared, so this raises "
                         "throughput without raising the request rate.")
    args = ap.parse_args()

    ds = dataset()

    if args.rebuild_csv:
        # No model calls, no API key needed: every answer is already saved.
        run_id = args.run_id or "full500"
        paths = run_paths(run_id)
        ids = ds.ordered_case_ids(args.source)
        written = write_output_csv(paths, ids, Path(args.out))
        print(f"rebuilt {args.out} from {run_id}: {written} rows")
        return 0

    settings = load_settings(profile=args.profile)

    if args.cases:
        case_ids = [c.strip() for c in args.cases.split(",") if c.strip()]
    else:
        case_ids = ds.ordered_case_ids(args.source)
    if args.limit:
        case_ids = case_ids[: args.limit]

    run_id = args.run_id or f"{args.profile}-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}"
    paths = run_paths(run_id)
    ledger = UsageLedger(paths.ledger, run_id)
    client = OpenRouterClient(settings, ledger, workers=args.workers)

    def sink(trace: CaseTrace) -> None:
        (paths.traces / f"{trace.case_id}.json").write_text(
            json.dumps(trace.as_json(), ensure_ascii=False, default=str),
            encoding="utf-8", newline="\n")

    print(f"run_id={run_id} profile={settings.profile} "
          f"text={settings.text_model} vision={settings.vision_model}")
    print(f"cases={len(case_ids)} workers={args.workers} state={paths.root}")

    total = len(case_ids)

    def progress(stats: dict, case_id: str, outcome: str) -> None:
        n = stats["solved"] + stats["failed"] + stats["skipped"]
        print(f"[{n}/{total}] {case_id} {outcome}", flush=True)

    stats = execute(
        case_ids, paths,
        lambda cid: solve_case(cid, client, ds, trace_sink=sink,
                               media_cache_dir=paths.media_cache),
        resume=not args.no_resume,
        on_error="continue" if args.continue_on_error else "stop",
        workers=args.workers,
        progress=progress,
    )
    print(f"solved={stats['solved']} skipped={stats['skipped']} failed={stats['failed']}")

    if stats["failed"]:
        print("not writing output.csv while cases are unsolved; rerun to resume")
    elif args.cases or args.limit:
        # A subset run must never overwrite the submission CSV with a short
        # one: output.csv has to carry every scored case. Re-solving a few
        # cases updates their saved results, and the CSV is then rebuilt from
        # all of them with --rebuild-csv.
        print(f"re-solved {stats['solved']} case(s); their saved results are "
              f"updated under {paths.cases}.")
        print(f"output.csv NOT written, because this was a subset run and the "
              f"submission CSV must hold every scored case. Rebuild it with:")
        print(f"    python {Path(__file__).name} --rebuild-csv")
    else:
        written = write_output_csv(paths, case_ids, Path(args.out))
        print(f"wrote {written} rows to {args.out}")
    return 1 if stats["failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
