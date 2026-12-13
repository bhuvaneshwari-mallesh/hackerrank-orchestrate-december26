# Are the Campaigns Working? — solution

An agent that recommends ad funding allocations for 500 client requests, and an
evaluator that audits its own output.

## Setup

Python 3.11 or newer. `ffmpeg` and `ffprobe` on `PATH` are needed only to read
video creatives; without them the agent reports the creative as unavailable
instead of failing.

```
python -m pip install -r code/requirements.txt
cp .env.example .env          # then put your key in .env
```

`.env` holds one value:

```
OPENROUTER_API_KEY=<your OpenRouter key>
```

The key is read from `.env` by `python-dotenv` and never passed on the command
line, written to a log, or printed. `.env` is gitignored and is not part of the
submission.

## Reproducing `output.csv`

One command. From an extracted `code.zip`, with `dataset/` beside `main.py`:

```
python main.py --profile prod --workers 8
```

From this checkout, where the code lives under `code/`:

```
python code/main.py --profile prod --workers 8
```

Either reads `dataset/marketing_requests.csv`, solves all 500 cases, and
writes `output.csv` beside `dataset/`. It takes about an hour and cost $7.14
at list prices on the submitted run.

The directory holding `dataset/` is found by walking up from the code rather
than by counting directory levels, so both layouts work without editing
anything -- `code.zip` ships the contents of `code/` at its root, so the code
sits one level shallower there than it does here. Set `ORCHESTRATE_ROOT` to
point at a dataset kept somewhere else.

State lives under `runs/<run-id>/`: one JSON file per case, one trace per case,
and the usage ledger. Re-running with `--run-id <id>` resumes and skips any case
already saved, so an interruption costs only the cases still outstanding.
`output.csv` is assembled from those per-case files and is never hand-edited —
if a case is missing, the run refuses to write the CSV rather than emit a short
one.

Useful flags: `--cases case_01,case_02` for a subset, `--limit N` for the first
N, `--profile dev` to use the free model slugs while developing, `--source
sample_marketing_requests.csv` for the 37 worked samples.

## How it works

The model decides; deterministic Python computes and verifies.

Every figure — cost per outcome, net value, a secondary rate, a cap, a budget
total — is produced by a Python tool reading the SQLite files, never by the
model. The model's job is the part that genuinely needs judgment: reading the
client's question and the campaign brief to work out what the request actually
asks for, weighing the evidence, interpreting creatives, and writing the
rationale.

This split matters because **`objective` is a label, not a formula.** Two cases
with `objective = net_value` can require different arithmetic, and the
operative rule is written into each question's prose — one ranks by net value
per dollar of observed spend, another states a per-ad contribution price that
appears in no column, another embeds a projection with a reservation price
subtracted. So nothing branches on the `objective` column alone, nothing is
decided by keyword-matching the question text, and no `case_id` is special-cased
anywhere. `case_id` is bound as a closure when the toolset is built, so the
model cannot even name another case's evidence.

The tools are `get_brief`, `list_candidates`, `get_all_metrics` (the whole
candidate set in one call), `get_metrics` (one pair, optionally with a unit
value or incentive the question states), `get_comparison`,
`get_video_segments`, `get_creative`, `describe_creative`,
`get_peer_benchmarks` and `propose_plan`.

### Verification, and what it does not cover

`propose_plan` recomputes the whole plan server-side and returns violations
rather than accepting a bad plan. It rejects: an unknown or duplicated
placement, a non-positive amount, a scope that is ineligible or belongs to
another case, a peer scope (benchmark-only, never fundable), an allocation over
`min(scope cap, ad-limit cap)`, a total over budget, a placement whose
confirmed secondary evidence fails the client's limit, one whose secondary
evidence has not settled by `as_of`, and a `net_value` case with no unit value
resolved. It also sends back a plan proposed before any candidate was
evaluated, so a ranking is never made blind.

It deliberately does **not** judge whether the chosen candidate was the best
one. Among placements that all pass the caps and the limit, nothing forces the
higher-value pick, because the ranking basis is stated per question. That is
the evaluator's job, and it is the place where real risk sits.

### One pair, several deliveries

An ad can run in the same scope across more than one delivery record, which
happens in 10 of the 500 scored cases. Funding, the scope cap, the ad limit and
`decision_metrics_json` are all keyed per (ad, scope), so a pair is reported on
its totals: total spend over total outcomes, total flagged over total reviewed.
Never the mean of per-delivery rates, which would weight a small delivery
equally with a large one.

No sample case has a duplicated pair, so the published answers do not settle
this. The data does: in all ten cases the pair's pooled spend exactly equals
the competing ad's single-delivery spend, so the dataset is built to compare
two ads at identical spend, and only the pooled figures make that comparison
mean anything.

It changes decisions. One case funds a different ad once its two deliveries
are read together (4.58 cost per outcome pooled, against 11.00 from the first
delivery alone), and another's pooled secondary rate fails a limit that either
delivery passed on its own. The funding gate stays per delivery, which is
stricter than pooling: a pooled rate that passes can still contain a measured
delivery that failed, and that disqualifies the pair.

### Evidence and the cutoff

`as_of` is the evidence cutoff, applied in the data layer so a model cannot
reach past it. A report counts only if `reported_on <= as_of`. A row carrying a
`settles_on` has no count by schema, so it reads as `status: "pending"` with a
null value and `meets_limit: null` — never as a measured zero. The distinction
drives a funding rule: a placement is funded only on confirmed evidence that it
meets the client's limit. Pending evidence leaves the money unallocated.

That rule is an interpretation of the problem statement, not a quotation from
it, so it was checked against the data before being enforced: across the 37
worked samples there are 64 placements whose secondary report settles after the
case's cutoff, and the published answers fund **none** of them. 64 to 0.

A further wrinkle, in one case of the 500: a delivery carries a complete audit,
and then a revision with no figure in it, dated before the cutoff and settling
after. The status follows the latest report, so the metric reads pending, and
the last complete figure is carried alongside it rather than discarded. That
case's own question states the rule — if the latest audit is pending, defer
that ad and use the settled alternative — which is the general lesson of this
dataset: the question's words govern, and a rule derived from the records alone
can contradict them.

### How comparison results are used

`get_comparison` returns an A/B comparison's arms with `changed_element` and
`held_fixed`, filtered to `reported_on <= as_of`.

A comparison is what licenses a claim about a *specific creative element*. The
agent may credit one element only when the comparison isolates it — same
audience, placement and offer, one thing varied. Where the arms differ in
several ways, the result is treated as comparing the whole ad, not one element
of it, and the rationale says so. For a language comparison, both the copy's
language and the audience's language setting are checked before either is
credited. Where a question asks for a next test, the comparison's structure is
reused to design it: which arm to hold fixed, what to vary, and the decision
rule to apply.

Comparisons also feed the creative work. `get_video_segments` gives per-segment
playbacks and CTA clicks with `mm:ss` windows, so a recommendation can name the
moment it refers to.

### Multimodal

The text model cannot see a `.jpg` or an `.mp4`. `describe_creative` sends the
file to the vision model and returns a grounded description — subject, on-image
wording quoted verbatim, framing, and for video what changes and when, from
four evenly spaced timestamped frames. Images are downscaled to a 768px longest
edge; video frames are extracted with `ffmpeg`.

Descriptions are cached by file *content* under `runs/_media_cache`, shared
across runs. The dataset holds 88 distinct media files, so vision calls across
an entire 500-case run are capped at 88 however many cases ask — a few cents.
A response truncated by the token limit is flagged and deliberately not cached,
so a half-sentence is never served later as a finished description.

The agent is told to call it only when the question turns on what the creative
*shows*. On a vision-heavy sample it fired on 2 of 8 cases — the two whose
questions ask about the footage — and those two reached opposite conclusions
about the same two ads, because one question requires a silent graphic with no
live performer and the other requires the live booth.

### Citations

`evidence_refs_json` is derived from the tool results in each case's trace,
the same way `decision_metrics_json` is, so every `source_id` names a record
the run genuinely retrieved and every `detail` is restated from the figures
rather than from the model's recollection. Left to the model this drifted three
ways — citing the tool it called rather than a record, listing bare ids with no
claim attached, and putting the claim under `description` where the contract
documents `detail`. A claim the model wrote about a record is kept when its
`source_id` resolves. A `comparison_id` that names no retrieved comparison is
set to null, with the observation kept and marked as the agent's own reading,
since a coined id reads as a comparison that exists.

## The evaluator

```
python evaluation/main.py --run-id <id>              # full audit
python evaluation/main.py --run-id <id> --no-judge   # deterministic only, no
                                                     # model calls at all
```

Add `code/` to those paths when running from this checkout. Other flags:
`--cases a,b,c` for named cases, `--judge-cached-only` to rebuild the report
from saved judgements without spending anything, `--seed-from <report>` to
recover judgements from a finished `evaluation.md`, and `--rejudge` to ignore
the cache.

Writes `code/evaluation/evaluation.md`: one verdict per scored `case_id`, on
the three axes the problem statement names — evidence, reasoning, decision.

It works in two layers, reported separately.

**Deterministic** (`code/evaluation/checks.py`) recomputes every figure from
the SQLite files and **does not call the agent's own tools.** That is the whole
point: an evaluator sharing the agent's arithmetic would agree with it wherever
it was wrong and certify its own bugs. This layer settles spend, outcome
counts, secondary rates, limit verdicts, caps, budget reconciliation,
eligibility, whether a cited source exists, and whether a claimed comparison is
actually available at the cutoff. It reads the per-case trace too, so it can
tell whether the brief was retrieved and whether every eligible candidate was
evaluated rather than a subset. A fail here is not debatable.

**Judged** (`code/evaluation/judge.py`) hands a model the question's own words,
the *recomputed* figures, and the agent's output, and asks whether the
reasoning follows, whether the creative claims are supported, whether a
proposed test answers the question and addresses cost and timing where asked,
and whether the ranking matches the rule that question states. It is given the
recomputed figures rather than the agent's, so it cannot be argued into
accepting a number the data contradicts. It is advisory and cannot overturn a
deterministic fail. If the judge cannot be reached, the case is reported as
unjudged — never as a pass.

A case's verdict on an axis is the worse of the two layers; its overall verdict
is the worst of its three axes.

The checks were calibrated against the 37 published worked plans, which must
pass: a check that rejects HackerRank's own answers is a broken check, not a
finding. Four of the first draft's checks did exactly that and were wrong —
they read a proposed future test as missing comparison data, demanded a
citation field the published format does not have, flagged funding nothing
where the question commits the budget elsewhere, and assumed an outright
ranking basis. They now return 33 pass and 4 warn on the samples, with no
fails.

Run against the real 500 the deterministic layer found 37 failures, every one a
defect in the agent, the evaluator, or both, and none visible from the samples:
the delivery pooling above, 205 cases citing a tool rather than a record, 26
coined comparison ids, and one superseded audit. After those fixes it returns
449 pass, 51 warn and no failures. The 48 remaining ranking warnings are cases
where no arithmetic can settle the question — one defines its own projection
rule, under which the funded ad yields 11 outcomes against 9 for the candidate
the check preferred — so they are referred to the judge rather than answered by
reading the question mechanically.

The test suite also corrupts known-good rows one field at a time and asserts
the specific check fires on the right axis, since an evaluator that passes
everything certifies nothing.

## Tests

```
python -m pytest tests -q          # from an extracted code.zip
python -m pytest code/tests -q     # from this checkout
```

No network and no API key: model calls are replaced by scripted fakes. The
suite covers the metric and limit arithmetic against hand-verified samples, the
loop's control flow, the validator's rejections, the vision cache and
truncation handling, the usage report, evaluator calibration and mutation
detection, and concurrency — the ledger under eight contending writers, the
shared rate-limit bucket, and resume behaviour.

## Cost, concurrency and reproducibility

Models are pinned by exact slug in `code/agent/config.py`: a text model for
reasoning and a vision model for creatives. If the provider serves a different
model than the one requested, the call is treated as an error rather than
accepted, because a silent substitution would invalidate the usage report.

`--workers 8` solves eight cases at once. Cases are independent; the shared
state is the rate-limit bucket and the usage ledger, both of which take their
own locks, and each worker gets its own SQLite connections and HTTP session.
The bucket is shared on purpose, so eight workers cap the *aggregate* request
rate rather than each getting an allowance. Retry and backoff are per worker,
with full jitter and `Retry-After` honoured, so throttled workers do not
re-converge.

Every model call — successes, failures and retries — is appended to
`runs/<id>/usage_ledger.jsonl` with its token counts and the cost the provider
reported. `evaluation/usage_report.md` is generated from that file, so the
figures are measured rather than estimated.

**Nondeterminism.** Temperature is 0, but the same prompt can still produce a
different tool order or wording between runs, and providers change behaviour
over time. The arithmetic does not move: every figure in `output.csv` is
computed by deterministic Python from the SQLite files, and `propose_plan`
re-verifies the plan before it is accepted, so the funded amounts, caps and
limit verdicts are reproducible even when the prose is not. What can vary
between runs is the rationale's wording, the choice of which creative to
examine, and — among candidates that are genuinely close on the question's
ranking rule — which one is funded.
