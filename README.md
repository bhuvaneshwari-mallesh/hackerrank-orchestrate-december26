# Are the Campaigns Working?

An agent that recommends ad-budget allocations across 500 real client requests — reading each client's free-text question and evidence, then handing every number to deterministic code before it reaches a decision.

**HackerRank Orchestrate, December 2026 — ranked 355 / 4,448 (top 8%), 72.8 / 100.**

| Component | Score |
|---|---|
| Code ZIP | 23.7 / 30 |
| Output CSV | 21.1 / 30 |
| AI interview | 18.9 / 30 |
| Chat transcript | 9.0 / 10 |

## What it does

Across 30 marketing campaigns and 500 scored client requests, the agent decides which ad to fund, in which market, and how much — using the client's own stated goal (cost per outcome, net value, or confirmed-outcome volume), the metric they need to protect, and only the evidence available as of each request's decision date. It reads creative images and video when the question turns on what they show, and proposes a follow-up test when the evidence on hand isn't enough.

## Architecture: the model decides, Python verifies

Every number in the output — cost per outcome, net value, a secondary rate, a spend cap, a budget total — is computed by a deterministic Python tool reading the source SQLite tables, never by the model. The model's job is the part that genuinely needs judgment: reading a client's question and campaign brief to work out what's actually being asked, weighing the evidence, interpreting a creative, and writing the rationale. When it proposes a plan, `validator.py` recomputes the whole thing server-side from the database and returns violations instead of trusting the submission.

```mermaid
flowchart TD
    Q["Client request<br/>question + brief + objective label"] --> LLM

    subgraph Agent["agent/ — judgment, never arithmetic"]
        LLM["LLM (loop.py)<br/>reads question prose, decides what<br/>evidence to pull and what to propose"]
        T["Tool layer (tools.py)<br/>get_brief · list_candidates · get_metrics<br/>get_comparison · get_video_segments<br/>describe_creative (vision)"]
        LLM -- "tool calls" --> T
        T -- "computed figures\n(from SQLite, not the model)" --> LLM
    end

    T -. reads .-> DB[("SQLite tables<br/>deliveries · outcomes · secondary<br/>reports · ad limits · scopes")]

    LLM -- "proposed plan" --> V

    subgraph Verify["validator.py — server-side, recomputes everything"]
        V["propose_plan<br/>re-derives caps, budget, secondary limit,<br/>eligibility from the database itself"]
    end
    V -. reads .-> DB
    V -- "violations\n(rejected, model retries)" --> LLM
    V -- "clean plan" --> CSV["output.csv<br/>500 scored rows"]

    CSV --> E

    subgraph Evaluator["evaluation/ — audits the agent, shares no code with it"]
        DET["checks.py (deterministic)<br/>recomputes every figure independently,<br/>never calls agent/tools.py"]
        JUDGE["judge.py (LLM judge)<br/>advisory: reasoning, evidence,<br/>decision quality"]
        DET --> JUDGE
    end
    DB -. reads independently .-> DET
    JUDGE --> REPORT["evaluation.md<br/>one verdict per case"]

    style Agent fill:#eef5ff,stroke:#6699cc,color:#1a1a1a
    style Verify fill:#fff3e0,stroke:#cc8800,color:#1a1a1a
    style Evaluator fill:#f1f8e9,stroke:#669933,color:#1a1a1a
```

This split exists for a specific reason. An earlier hackathon attempt (October 2026) scored poorly because it was a deterministic if/else system wearing an agent's clothing — branching on keywords and case IDs rather than actually reasoning over the request. This build was designed against that failure mode directly, not cosmetically: `objective` (`cost_per_outcome` / `net_value` / `max_confirmed_outcomes`) is treated in the code and the prompt as a *label*, not a formula — the same label covers different arithmetic in different requests, with the real rule stated in each question's own prose. Nothing in the codebase branches on `case_id` or keyword-matches the question text; `case_id` is bound as a closure when the toolset is built per request, so the model can't even name another case's evidence. What makes it a real agent isn't that the LLM talks — it's that the LLM's actual judgment (which rule applies, what the evidence supports) determines the outcome, while arithmetic it could get wrong is taken out of its hands entirely.

## Two engineering stories

**The scope-cap bug, and why my own evaluator missed it too.** `case_scopes.max_spend_usd` is the total room available in one approved market, shared by every ad funded there — not an allowance each ad gets separately. `validator.py` initially checked each allocation against that cap individually, so a plan that funded two ads in the same market could give each the *full* cap and overspend the market by up to 2x. It shipped that way into the first full run: **29 of 500 cases overspent an approved market.**

The telling part is that my own evaluator (`checks.py`), built specifically to audit the agent's output, had exactly the same bug — it compared allocations one at a time too — so it certified all 29 as passing. Two independently written programs, sharing no code, still shared the same *wrong assumption* about what the cap meant, so neither caught it. What finally surfaced it was a fresh subagent audit I deliberately gave zero prior context: no conversation history, just the finished code and output files, told to verify independently rather than trust the repo's own README. It checked the published worked samples directly and found that `sample_output.csv`'s `case_16` funds two ads in one scope summing to *exactly* that scope's cap — which only makes sense if the cap is shared. The lesson wasn't "write more tests" — I had tests, they tested the same wrong premise. It was that independent verification needs independence of *assumption*, not just of code, and that a fresh pair of eyes with no stake in the existing design is sometimes the only way to see a premise you've stopped questioning. Fixed in both places, pinned with regression tests built directly on the published sample rather than on my own reasoning, and the 29 cases were regenerated through the real agent — never hand-patched.

**Giving the judge a way to disagree with a check, instead of disagreeing with the agent.** The LLM-judge layer (`judge.py`) scored each case pass/warn/fail on evidence, reasoning, and decision. Twice, the judge concluded the agent was *right* and one of my deterministic findings was *wrong* — but "fail" was its only way to flag disagreement, so it wrote the rebuttal into the reason text while the recorded verdict still read as the agent failing. One case's stored judgement ends "...the agent's reasoning is correct, and the flagged 'possibly_misranked' finding is wrong" — and was still counted as a failure in the report. The fix was a fourth verdict, `finding_rejected`: sound on that axis *and* one of my own checks is wrong. It clears an advisory warning (the judge's call to make) but never a deterministic failure (recomputed straight from the records, not the judge's to overturn). The report now tells those two situations apart instead of collapsing them into the same word.

## Running it

```bash
python -m pip install -r code/requirements.txt
cp .env.example .env    # fill in OPENROUTER_API_KEY
python code/main.py --profile prod --workers 8
```

That reads `dataset/marketing_requests.csv`, solves all 500 requests through OpenRouter (pinned model slugs in `agent/config.py`), and writes `output.csv` — about an hour, ~$7.70 at measured cost. `--profile dev` uses free-tier model slugs for iterating without spending anything. State lives under `runs/<run-id>/`, keyed per case, so an interrupted run resumes rather than restarts.

Evaluate a completed run:

```bash
python code/evaluation/main.py --run-id <id>              # full audit, deterministic + judged
python code/evaluation/main.py --run-id <id> --no-judge   # deterministic only, no model calls
```

Tests (no network, no API key — model calls are scripted fakes):

```bash
python -m pytest code/tests -q
```

110 tests, covering the metric/limit arithmetic against hand-verified figures, the validator's rejections, concurrency (the usage ledger under 8 contending writers, shared rate-limit bucket, resume behavior), and evaluator mutation tests that corrupt a known-good row one field at a time and check the right axis fires.

## Known limitations — documented scope decisions, not hidden flaws

- **The tool layer can hide a record the question explicitly names.** Two scored requests instruct the agent to use a specific delivery record as a reference point; in both, that delivery belongs to a scope `list_candidates` marks ineligible for the case, so the tool never surfaces it and the agent can't cite it. The agent's funding decision in both cases is still correct — the gap is in what evidence it can *reach*, not in what it does with what it has. Not fixed before submission; it would mean changing what "eligible" filtering means for a reference-only lookup versus a fundable candidate.
- **The submitted trace doesn't cover this session's own final turns.** Agent-trace export copies the live Claude Code session JSONL from disk; because the session producing the final packaging work was still open when it was last exported, that export can't contain its own tail end. Documented in the submission's `log.txt` rather than silently shipped.
- **One pair of ads sharing a delivery record gets pooled totals, not per-delivery means.** Where an ad runs across more than one delivery in the same scope (10 of 500 cases), the agent reports total spend over total outcomes rather than averaging per-delivery rates — correct because a mean would weight a small delivery as heavily as a large one, but it means the per-delivery funding gate (stricter than the pooled rate) is the binding constraint, which is worth knowing if you're reading `decision_metrics_json` directly.
