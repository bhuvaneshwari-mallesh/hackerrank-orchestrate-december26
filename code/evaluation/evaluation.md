# Evaluation

Generated 2026-12-13T11:04:55+00:00 from `output.csv` against `marketing_requests.csv`.

Each case is reviewed on three axes, as the problem statement asks: **evidence** (were the right records retrieved, from the correct scope, at or before the cutoff), **reasoning** (are the metrics computed from the right records, do the creative claims follow, does a proposed test answer the question) and **decision** (does the plan follow the objective and respect eligibility, budget and the secondary limit).

Two layers produce each verdict:

- **Deterministic.** Every figure is recomputed from the source records by `code/evaluation/checks.py`, which reads the SQLite files directly and does not call the agent's own tools. An evaluator that reused the agent's arithmetic would agree with it wherever it was wrong, so this layer is written independently. It settles spend, outcome counts, secondary rates, limit verdicts, caps, budget reconciliation and eligibility.
- **Judged.** A model reads the question's own words and says whether the reasoning follows from the recomputed figures, since `objective` is a label and the operative ranking rule is stated per case. It is given the recomputed figures, not the agent's, so it cannot be argued into accepting a number the data contradicts. It is advisory and cannot overturn a deterministic fail.

A case's verdict on an axis is the worse of the two layers, and its overall verdict is the worst of its three axes.

## Summary

- Cases evaluated: **500**
- Judged by model: **500**
- Pass: **400** · Warn: **91** · Fail: **9**

### By axis

| axis | pass | warn | fail |
|---|---|---|---|
| evidence | 470 | 26 | 4 |
| reasoning | 448 | 45 | 7 |
| decision | 469 | 30 | 1 |

### Most frequent deterministic findings

| severity | code | cases |
|---|---|---|
| warn | `possibly_misranked` | 27 |
| warn | `proposed_test_underspecified` | 3 |
| warn | `candidates_not_evaluated` | 1 |

### Cases to look at first

[case_217](#case_217), [case_245](#case_245), [case_263](#case_263), [case_293](#case_293), [case_308](#case_308), [case_385](#case_385), [case_587](#case_587), [case_611](#case_611), [case_643](#case_643)

---

## Verdicts

### case_36

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_The agent soundly chose ad_09: both candidates satisfy the <=6% limit, ad_09 yields the higher signed contribution, and the entire $125 block is allocated to it, so evidence, reasoning, and decision all pass._

- _evidence_ (pass): Agent cites outcome and secondary reports for both ad_09 and ad_11 in scope_1379, matching the recomputed records; the $22/$25 terms effective 2026-12-15 precede the 2026-12-16 cutoff, and eligibility plus limit status for both candidates are covered.
- _reasoning_ (pass): Both variants meet the <=6% late-fulfillment limit, so the maximize-contribution rule decides. Signed contribution ranks ad_09 (280 x $22 = $6,160) above ad_11 (224 x $25 = $5,600), consistent with the agent's net_value ordering (4,819.36 vs 4,259.36).
- _decision_ (pass): The full $125 block is funded to ad_09, the eligible product with the higher signed contribution that also preserves the service limit; nothing is held back and no competing commitment exists, so the plan follows the objective.

### case_37

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-15 · 3 candidate(s) · 2 funded

_The agent correctly identifies ad_98 as the credited creative via delivery data, funds it in both markets at cap, and leaves remainder unallocated per constraints._

- _evidence_ (pass): Agent cites confirmed delivery-level outcome reports and secondary reports for all three candidates, matching recomputed figures and respecting as_of cutoff.
- _reasoning_ (pass): Agent correctly prioritizes lower cost_per_outcome (ad_98 $6.79 vs ad_97 $11.88 in same scope) and funds both ad_98 scopes at their allocatable caps, per account note to use delivery-level results.
- _decision_ (pass): Plan funds ad_98 in both approved markets at full caps ($100), respects allocatable_cap_usd limits, meets secondary uninstall constraint, and leaves $30 unallocated as no other eligible placements exist.

### case_38

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent correctly chose ad_67 in scope_329—the lowest cost-per-outcome creative within the 8% cancellation cap—and allocated the full $145 to it._

- _evidence_ (pass): The agent relied on the two eligible, confirmed scope_329 records (ad_67, ad_68) and cited matching outcome and secondary reports for each; ineligible ad_67 scope_330 was rightly excluded. Relevant record coverage is complete.
- _reasoning_ (pass): ad_67 and ad_68 both satisfy the <=8% cancellation cap (8.0% and 6.0%), and ad_67's $2.62 cost per outcome is lower than ad_68's $3.31, so the selection follows the question's cost-per-outcome rule.
- _decision_ (pass): The full $145 goes to the best eligible creative, ad_67 in scope_329, which meets the 8% cap exactly; nothing is held back and no budget is committed elsewhere, matching the objective.

### case_41

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-12 · 3 candidate(s) · 1 funded

_The agent soundly claims the single opening-line edit cut cost per confirmed gift claim 56% (to $3.80) within the <=8% rejected-claim limit and correctly funds ad_147 in Greater London while noting West Midlands only once eligible._

- _evidence_ (pass): Recomputed records show ad_147 and ad_21 in scope_140 are eligible with confirmed outcomes and secondary rates 6.86% and 7.27%, both under the "<=8%" limit; the agent cites ab-test_41 and the ad/outcome reports, with delivery 2026-11-23 before the 2026-12-12 cutoff.
- _reasoning_ (pass): The test held "Audience eligibility, platform and placement... total arm spend ($665.35 each)" fixed and changed only the opening line, so the $8.64→$3.80 (56%) cost-per-outcome gain follows from the single edit; both arms meet rejected_eligible_area_claim_rate <=8%.
- _decision_ (pass): The plan puts the full $135 budget into ad_147 in scope_140, the lowest cost-per-outcome eligible arm meeting the secondary cap, exactly at its "scope_cap_usd": 135.0; the question gives no reason to withhold funds.

### case_43

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-24 · 2 candidate(s) · 1 funded

_The agent correctly identified ad_41 as the lowest cost-per-outcome option, verified all constraints, and allocated the full $160 within its cap._

- _evidence_ (pass): The agent used the recomputed source figures for ad_41 and ad_42, both eligible, confirmed, and within the return-rate limit, and cited the outcome and secondary reports for each ad.
- _reasoning_ (pass): The question asks for the lowest cost per outcome; ad_41 at $4.15 beats ad_42 at $7.54, both exceed the 9-outcome minimum, and both meet the <=10% return-rate cap. The ranking and constraint application match the question's rule.
- _decision_ (pass): Funding ad_41 up to its $160 allocatable cap commits the full $160 budget to the cheapest qualifying option, leaving nothing unallocated, which is lawful since ad_41's cap equals the budget.

### case_44

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_The agent correctly identifies ad_50 as the lead, supported by the cited records, with a ranking and funded plan consistent with the question's contribution-maximizing rule and service limit._

- _evidence_ (pass): The agent cites outcome and secondary reports for both ads in scope_1380, matching the authoritative recomputed records (200 vs 160 qualifying outcomes; 4.29% vs 4.84% late delivery), all confirmed and within the <=8% limit, using contribution terms effective 2026-12-15, before the 2026-12-16 cutoff.
- _reasoning_ (pass): Both ads meet the service limit (4.29%, 4.84% <= 8%). Under the question's rule (signed contribution per qualifying unit), ad_50 = 200 x $22 = $4,400 versus ad_51 = 160 x $25 = $4,000; the agent's net_value ranking (3,624.9 vs 3,224.9) agrees because spend is identical, so ad_50 correctly leads.
- _decision_ (pass): The plan funds ad_50, the higher-contribution product that meets the delivery limit, at the full $125 scope cap with $0 unallocated, respecting the single-block budget and the <=8% service limit.

### case_46

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-11 · 4 candidate(s) · 1 funded

_The agent soundly used available data to select the lower-cost variant meeting all constraints, though the requested delivery_1963 benchmark was absent from the evidence._

- _evidence_ (pass): Agent used the recomputed source records for eligible candidates (ad_58 and ad_61 in scope_1082) and cited corresponding outcome and secondary reports; delivery_1963 was not in the provided data.
- _reasoning_ (pass): Agent correctly ranked by cost_per_outcome (lower better), both candidates meet secondary failure-rate limit, and chose ad_58 ($4.14 vs $5.64) within its allocatable cap, matching the question's objective.
- _decision_ (pass): Full $135 allocated to ad_58 in scope_1082 respects the allocatable cap and budget, answers where to spend for first verified cross-posts, and leaves no budget unallocated contrary to any stated constraint.

### case_47

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-10 · 3 candidate(s) · 1 funded

_The agent correctly cites the eligible scope_177 A/B records, ranks ad_162 over ad_58 by cost_per_outcome under the secondary failure cap, and funds only the eligible lowest-cost option while noting scope_178 is excluded._

- _evidence_ (pass): Cites ab-test_47 and outcome/secondary reports for both eligible scope_177 arms (ad_58, ad_162), matching the authoritative recomputed figures; correctly notes scope_178/ad_61 is ineligible (eligible: false) and excluded.
- _reasoning_ (pass): Ranks by cost_per_outcome (the stated objective) among eligible arms meeting the <=12% failure limit; ad_162 ($4.36) beats ad_58 ($9.44), both confirmed and within limit, so attribution to the single opening-line edit follows from the held-fixed A/B test.
- _decision_ (pass): Funds the lowest cost-per-outcome eligible candidate (ad_162 in scope_177) with the full $135 within the $135 scope cap, respects the secondary limit, and does not fund ineligible scope_178 despite its higher outcome count.

### case_48

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-16 · 3 candidate(s) · 1 funded

_The agent correctly identifies the single opening-line edit as the claimable driver, funds the lower cost-per-outcome variant within the cap, and scopes repetition appropriately._

- _evidence_ (pass): Cites ab-test_48 plus outcome/secondary reports matching the authoritative figures ("ad_54 44 outcomes on $342.36"; "ad_160 100 outcomes on $342.36") and correctly sets aside ineligible ad_55 (scope_174). Right records, cited, relevant.
- _reasoning_ (pass): Operative rule is cost_per_outcome with no-show <=20%: ad_160 $3.42 beats ad_54 $7.78; both no-show rates (19.2%, 18.75%) are <=20%. The 56% single-edit claim follows from the held-fixed A/B test.
- _decision_ (pass): Funds ad_160 the full $130 scope_173 cap (budget_usd 130, scope_cap_usd 130.0), leaves $0 unallocated, and marks scope_174 ineligible now with a future test. Respects budget, cap, and objective.

### case_49

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-22 · 4 candidate(s) · 1 funded

_The agent correctly funds the cheapest eligible, guardrail-passing delivery (ad_72 scope_666 at $5.98 per outcome) within budget, though its device/OS breakdown claim is not evidenced by the figures._

- _evidence_ (pass): Agent restricted to eligible rows (scope_666, scope_668), correctly excluding ineligible scope_669/667, and cited four source reports covering both eligible candidates. Coverage of relevant records is complete; no post-cutoff or unverified records are relied on.
- _reasoning_ (warn): Ranking by cost_per_outcome among eligible, guardrail-passing candidates is correct ($5.98 scope_666 beats $8.70 scope_668; both <=10%). But the claimed "device/OS (iOS vs Android) breakdown" and Parbhani/Amul/Facebook details are not in the recomputed figures; the evidenced breakdown is the eligible ad/scope rows.
- _decision_ (pass): Funds the most efficient eligible delivery (ad_72 scope_666, $5.98/outcome) with the full $150, within the $150 scope cap, leaving $0 unallocated and meeting the <=10% invalid-code guardrail. Matches the cost_per_outcome objective.

### case_50

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $166.0 · cutoff 2026-01-27 · 3 candidate(s) · 2 funded

_Agent correctly selects the only model-check creative that meets the rejection-rate limit for the NYC test, pairs it with the compliant Chicago rollout, respects all caps and the Jan 31 reporting deadline, and leaves budget unallocated as required._

- _evidence_ (pass): Agent cites the three recomputed candidates and their outcome/secondary reports (1499, 819, 1501, 820, 1503, 821). The signed NY placement quote is reflected in ad_01's ad_limit_cap_usd=47 from the authoritative data. Coverage is complete and relevant.
- _reasoning_ (pass): Conclusions follow: ad_01 scope_287 is the only candidate with model-check creative and meets secondary limit (8.33% ≤12%). ad_05 scope_288 meets secondary limit (8.89%) for Chicago rollout. ad_05 scope_287 fails secondary limit (14.29% >12%) and is excluded. Timing analysis uses the quote's Jan 28 slot plus two-day fulfillment to meet Jan 31 deadline.
- _decision_ (pass): Plan funds NYC test (ad_01) at its $47 cap and Chicago rollout (ad_05 scope_288) at its $68 cap, respecting allocatable caps. Leaves $51 unallocated because no other eligible candidate meets the secondary limit, which the question allows. Objective satisfied: NYC test with model-check creative, Chicago rollout reserved.

### case_52

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-22 · 4 candidate(s) · 1 funded

_Agent soundly selects control variant ad_71 using pilot data, meets all constraints, and answers each question requirement, though artwork clearance citation is absent._

- _evidence_ (warn): Agent cites pilot, outcome, and secondary reports for metrics but does not include a source reference for the signed storefront artwork clearance (ad-limit_703, ad-limit_704) that the question explicitly requires checking.
- _reasoning_ (pass): Conclusions follow recomputed figures: ad_71 has lower cost per outcome ($7.34 vs $8.80), both meet invalid code rate limit, assignment audit reconciled, new opening line credited with no improvement, clean comparison provided, and artwork clearance conditions stated.
- _decision_ (pass): Plan funds ad_71 at its $150 allocatable cap, matching the pilot's best performer and respecting the cap; budget fully allocated lawfully, and all question directives (reserve slot, reconcile audit, credit opening line, check clearance) are addressed.

### case_54

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $160.0 · cutoff 2026-03-26 · 3 candidate(s) · 1 funded

_The agent correctly applied the question's projection rule, chose ad_41 (11 projected retained orders vs ad_42's 7), both within the returns ceiling, and lawfully left $10 unallocated._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_41', 'scope_336') at 108.0 while ('ad_42', 'scope_336') at 156.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent cited eligible in-scope records (ad_41/scope_336, ad_42/scope_336) with outcome and secondary reports, and correctly excluded ineligible ad_41/scope_337; all figures come from the recomputed source records.
- _reasoning_ (pass): Applied the question's projection rule: floor(150/1453.08×108)=11 vs floor(71/1453.08×156)=7; both pass the <=10% return ceiling, so ad_41 ranks first on projected retained orders, as the question requires.
- _decision_ (pass): Funds one complete block, ad_41 at $150 (within its $150 allocatable cap), the booking supporting more retained orders (11 vs 7); $10 unallocated is lawful because only one booking may be taken.

### case_55

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-19 · 3 candidate(s) · 1 funded

_Agent correctly funds ad_47 to its $60 cap, leaves $60 unallocated due to ad_46's zero outcomes, and recommends a follow-up creative test for ad_46 per the account note's zero-count condition._

- _evidence_ (pass): Agent cites outcome-report_1661 (ad_46 zero outcomes), secondary-report_897 (ad_46 secondary 5.52% ≤8%), outcome-report_1659 (ad_47 60 outcomes), secondary-report_898 (ad_47 secondary 5.31% ≤8%), matching recomputed figures at cutoff.
- _reasoning_ (pass): Ad_46 has settled count zero (0 qualifying outcomes), triggering account note condition for follow-up test. Ad_47 meets cost_per_outcome ($5.28) and secondary limit; its allocatable_cap_usd=$60 respects ad_limit_cap. Zero outcomes make ad_46 unfundable under cost_per_outcome, leaving $60 unallocated.
- _decision_ (pass): Plan allocates $60 to ad_47 (its cap), leaves $60 unallocated per caps and zero outcomes, and recommends follow-up creative test for ad_46 as account note requires when settled count is zero.

### case_57

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-15 · 4 candidate(s) · 1 funded

_The agent correctly treated delivery_1967 as unavailable, chose the lowest cost-per-qualifying-household eligible ad (ad_28) that meets the <=10% transfer-failure limit, and allocated the full $145 budget within its cap._

- _evidence_ (pass): The agent used the eligible scope_1085 records for both ads, correctly excluded ineligible scopes 1084 and 1086, and cited outcome and secondary reports. It addressed delivery_1967 by noting it is absent from the case's eligible scopes/deliveries, so it is not a usable benchmark.
- _reasoning_ (pass): The question's rule is lowest cost per qualifying household (four active lines plus completed ports) with transfer failure rate <= 10%. ad_28 ($5.10, 84 outcomes, 6.67%) beats ad_29 ($6.30, 68 outcomes, 6.67%); both meet the limit. The ranking follows the figures.
- _decision_ (pass): The plan funds ad_28 in scope_1085 with the full $145, exactly at its $145 cap, leaving $0 unallocated. The question gives no reason to hold back or commit elsewhere, and ad_28 is the lowest-cost eligible option meeting the secondary limit.

### case_58

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-28 · 3 candidate(s) · 1 funded

_The agent correctly cites pre-cutoff evidence, concludes the newer ad_184 is unverified (pending) and must wait until 2026-09-01, and funds the verified incumbent ad_131 within budget—sound on all three axes._

- _evidence_ (pass): Cited pre-cutoff records (ab-test_58, outcome-report_1450, outcome-report_5213/5215) and correctly treated ad_184 as outcome_status "pending" at the 2026-08-28 cutoff while ad_131 is "confirmed" with 55 outcomes; excluded ineligible ad_132 (eligible: false). Coverage of eligible scope_241 marketers is right.
- _reasoning_ (pass): The question asks whether to finance the newer ad (ad_184). Its outcomes are null/pending, so cost_per_outcome is unavailable and it has not passed the first-publication check; ad_131 is "confirmed" at $11.20 and meets the <=10% limit. Holding ad_184 and funding the verified incumbent follows directly.
- _decision_ (pass): The plan funds only ad_131 ($120, within its scope_cap_usd 120) and commits nothing to ad_184, which is not verified by the 2026-08-31 deadline (check settles 2026-09-01). This respects holding back the unready newer ad and the cost_per_outcome objective.

### case_59

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `net_value` · budget $135.0 · cutoff 2026-07-24 · 3 candidate(s) · 1 funded

_Agent selected ad_101 via correct net-value calculation but did not cite contribution-term sources._

- _evidence_ (warn): Cited historical outcome and secondary reports matching recomputed figures for both ads, but omitted citation for signed contribution terms ($9.20/$6.30) required by the question.
- _reasoning_ (pass): Correctly applied question's formula: projected outcomes via floor(reservation × historical outcomes/$), net value = (contribution − incentive) × projected − reservation, verified secondary rate ≤8%, and picked higher net value (ad_101 46.65 > ad_102 26).
- _decision_ (pass): Funded ad_101 at its $135 allocatable cap, used only one reservation, and allocated full budget because both options showed positive net value, adhering to the question's constraints.

### case_60

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-23 · 3 candidate(s) · 1 funded

_The agent correctly excluded ad_72/scope_342 for breaching the 10% invalid-code cap and allocated the full $150 to the only feasible placement, ad_71/scope_343, so the decision is sound on all three axes._

- _evidence_ (pass): Cited outcome and secondary reports for both eligible placements (ad_72/scope_342, ad_71/scope_343), matching the recomputed eligible set; the ineligible scope_344 row is properly excluded by eligibility.
- _reasoning_ (pass): Applies the <=10% invalid-code cap as a hard filter, then cost_per_outcome among feasible placements: ad_72 ($6.22) is excluded at 11%, ad_71 ($9.34 at 8%) is selected, matching the question's constraint-then-optimize rule.
- _decision_ (pass): Funds the only feasible placement, ad_71/scope_343, with the full $150, exactly its $150 scope cap, leaving $0 unallocated; respects the hard cap and the client's budget.

### case_61

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-17 · 3 candidate(s) · 1 funded

_The agent correctly breaks the cost_per_outcome tie between ad_63 and ad_64 using the placement-approval creative constraint, funds ad_64 within budget and cap, meets the secondary limit, and proposes a test for the unverifiable open question._

- _evidence_ (pass): Agent cited recomputed source records for both eligible ads (ad_63, ad_64) covering the primary outcome and secondary-limit checks, and correctly excluded ineligible ad_164; coverage matches what the question requires.
- _reasoning_ (pass): ad_63 and ad_64 tie on cost_per_outcome ($8.14) and both meet the <=5% rejection limit, so the question's placement-approval rule (football-season first-app-session explainer) is the tiebreaker; the agent applies it to choose ad_64 and candidly notes no A/B data exists to judge whether a plainer explainer improves opens.
- _decision_ (pass): The plan funds ad_64 with the full $140 at its $140 scope cap - the tied-best cost-per-outcome ad that also satisfies the placement constraint and secondary limit - respecting the budget, objective, and specifying what creative to keep visible plus a test for the open question.

### case_62

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-07 · 2 candidate(s) · 1 funded

_The agent correctly identifies ad_136 as the only fundable candidate, allocates its $62.0 cap, and lawfully leaves the remaining budget unallocated because ad_135 has zero allocatable capacity._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_136', 'scope_675') at 5.59 while ('ad_135', 'scope_674') at 4.07 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the recomputed source figures for both candidates, cited outcome and secondary reports, and correctly noted ad_135's allocatable cap is 0.0 and ad_136's is 62.0, all at or before the 2026-10-07 cutoff.
- _reasoning_ (pass): The question's operative rule is cost_per_outcome, but ad_135 cannot receive new spend (allocatable_cap_usd = 0.0), so ranking it first is irrelevant. The agent correctly funds the only candidate with capacity, ad_136 at $62.0, and leaves $63.0 unallocated because no other eligible placement has capacity.
- _decision_ (pass): The funded plan respects the caps and the question's instruction that a candidate cannot be funded above its allocatable_cap_usd. Leaving $63.0 unallocated is lawful since ad_135 has zero capacity and no other candidate exists.

### case_63

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $145.0 · cutoff 2026-03-13 · 3 candidate(s) · 1 funded

_The agent correctly applied the question's projection rule, chose ad_28 (15 projected outcomes vs ad_29's 9), respected the single-block signed-amount constraint and budget, and cited the right eligible records; the misranking warning is unfounded._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_28', 'scope_345') at 48.0 while ('ad_29', 'scope_345') at 64.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent cites both eligible blocks (ad_28/scope_345: 48 outcomes, 7.69%; ad_29/scope_345: 64 outcomes, 7.46%) from source reports and correctly excludes the ineligible ad_28/scope_346 record. Coverage of the decision-relevant records is complete.
- _reasoning_ (pass): The agent applies the question's stated projection formula, floor(quote / spend × outcomes): ad_28 → 15, ad_29 → 9, and checks both against the <=10% transfer-failure ceiling. It ranks by projected count as the question requires; the flagged 'misranked' warning wrongly compares raw outcomes (48 vs 64) instead of the projected counts.
- _decision_ (pass): The plan books one complete block at its signed amount (ad_28 at $131), within the $145 budget, with no partial block and $14 left unallocated. It selects the block projecting more completed households (15 vs 9), matching the max_confirmed_outcomes objective.

### case_64

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-27 · 3 candidate(s) · 1 funded

_The agent soundly funds ad_132, breaking the cost-per-outcome tie with the lower failure rate and the placement-approval creative rule, and correctly leads with the high-level benefit rather than draft-to-publish._

- _evidence_ (pass): The agent used the two eligible scope_1089 ads (ad_131, ad_132), correctly excluded ineligible ad_134, and cited outcome and secondary reports for both; coverage matches the case and cutoff.
- _reasoning_ (pass): ad_131 and ad_132 tie on cost_per_outcome ($8.17) and both meet the <=10% failure limit, so the question's placement-approval mandate (views-without-conversions creative/copy, benefit before draft-to-publish) decides in favor of ad_132; the conclusion follows.
- _decision_ (pass): Funds ad_132 with the full $120 (within the $120 scope cap), keeps the mandated views-without-conversions copy/CTA visible, places the high-level benefit first, and unallocates $0, respecting the budget and objective.

### case_65

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-09 · 3 candidate(s) · 1 funded

_The agent correctly explains the scheduled-vs-confirmed gap and allocates the full $135 to ad_58 in scope_347, the lower cost-per-outcome option ($4.36 vs $5.90) that meets the <=12% failure-rate limit and its cap._

- _evidence_ (pass): Agent cited outcome, secondary, and delivery records for both eligible candidates (ad_58 and ad_61 in scope_347) and its figures match the authoritative recomputed values; the ineligible scope_348 is correctly excluded. No post-cutoff records appear to be used.
- _reasoning_ (pass): The operative rule is cost per outcome: ad_58 ($4.36) beats ad_61 ($5.90), both satisfy the <=12% failure-rate limit, and the $135 allocation equals scope_347's cap. The allocation conclusion follows from the figures.
- _decision_ (pass): The plan funds the lower cost-per-outcome candidate (ad_58, scope_347) in full within its $135 cap, spends the entire budget, meets the secondary constraint, and holds nothing back, which the question does not require.

### case_67

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-19 · 3 candidate(s) · 1 funded

_The agent cites the eligible confirmed records, ranks ad_124 over ad_123 on net_value under the <= 8% return-rate rule, and funds ad_124 scope_349 with the full $155, so the plan is sound._

- _evidence_ (pass): The agent cites outcome-report_1696/1695 and secondary-report_912/913 for the two eligible scope_349 rows, matching the authoritative recomputed figures, and correctly omits the eligible:false scope_350 row; coverage is the eligible, confirmed records at cutoff.
- _reasoning_ (pass): The question's rule: spend on paid, fulfilled (retained eligible) orders after returns, maximizing net_value with coastal_collection_return_rate <= 8%. ad_124 ($3,745.92 net_value, 112 outcomes, 6.32%) beats ad_123 ($2,401.92, 80 outcomes, 5.74%); both pass the limit, so the ranking follows.
- _decision_ (pass): The question asks where the next $155 goes; ad_124 scope_349 has scope_cap_usd 155.0 and is the top eligible net_value performer meeting <= 8%, so funding it fully with $0 unallocated respects the budget, cap, and objective.

### case_68

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-27 · 3 candidate(s) · 1 funded

_The agent soundly picked ad_92 (lowest cost per retained order, return rate within the ≤10% cap), spent the full $125 within the scope cap, and used the New Balance delivery_1977 peer (2.27% CTR; time-limited discount with 'Get Directions' CTA) as the engagement target and creative idea._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_92 cites no timestamp, image detail or line of copy

- _evidence_ (pass): Cited the outcome and secondary reports for both eligible scope_1092 candidates (ad_92, ad_93) and used delivery_1977 as the reference extract; the ineligible scope_1093 row was correctly excluded. Peer benchmark references delivery_1977/ad_95.
- _reasoning_ (pass): Applied the stated cost_per_outcome rule: ad_92 ($4.54) beats ad_93 ($6.19). Both satisfy the ≤10% return-rate limit (6.25%, 7.35%), so the lower-cost compliant option is ad_92.
- _decision_ (pass): Allocated the full $125 to ad_92, equal to the scope_1092 cap, with $0 unallocated; the question gives no reason to hold back, so the plan follows the cost_per_outcome objective and secondary limit.

### case_70

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-23 · 2 candidate(s) · 1 funded

_The agent correctly applies the >=8 confirmed-outcome gate and cost_per_outcome ranking, cites the relevant source reports, and funds ad_92 in full, so the decision is sound._

- _evidence_ (pass): The agent cites outcome-report_1703/1701 and secondary-report_915/916, covering both scope_351 candidates with confirmed outcomes and return rates at the cutoff. The two generic refs add nothing but do not undermine coverage or relevance.
- _reasoning_ (pass): Both options clear the question's >=8 confirmed-outcome gate (19 and 10) and the <=10% return-rate limit. The agent then ranks by the stated cost_per_outcome objective, choosing ad_92 at $4.18 over ad_93 at $7.95, which follows from the figures.
- _decision_ (pass): The plan commits the full $125 to ad_92, which has no scope cap, satisfies the 8-outcome prerequisite and return-rate limit, and follows the cost_per_outcome objective with no reason to hold money back.

### case_71

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-16 · 3 candidate(s) · 1 funded

_Agent correctly chooses ad_201 as the rollout-ready variant, documents the completed A/B test results, and proposes a compliant follow-up test._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_201 cites no timestamp, image detail or line of copy

- _evidence_ (pass): Agent cites recomputed source records (outcome-report_5234/5235, secondary-report_2044/2045, delivery_1978/1979) and video segments (558-560) for creative details, all dated before the 2026-07-16 cutoff.
- _reasoning_ (pass): Selection of ad_201 follows the cost_per_outcome objective (9.94 vs 13.45) with both arms meeting the ≤10% return limit; follow-up test proposes a single creative edit (moving outdoor scene to hook) while holding cue, audience, placement, offer, destination, CTA fixed.
- _decision_ (pass): Full $150 allocated to ad_201 respects its allocatable_cap_usd of 150 and the cost_per_outcome objective; plan cites timestamp 00:31-00:35 and image detail for go-live decision.

### case_72

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-21 · 3 candidate(s) · 1 funded

_The agent soundly applied the cost_per_outcome rule, funded ad_85 in scope_1097 within its cap while meeting the failure-rate limit, and answered the Meesho engagement-target and creative-idea requests with cited peer detail._

- _evidence_ (pass): The agent used the two eligible in-scope candidates from the authoritative recomputed figures (ad_85 and ad_86 in scope_1097) and cited outcome and secondary reports for each. It correctly excluded the ineligible ad_86/scope_1098 record, which cannot be funded.
- _reasoning_ (pass): The ranking follows the question's cost_per_outcome rule: ad_85 at $5.23 beats ad_86 at $6.46, and both meet the <=10% delivery-failure limit. The $120 allocation stays within ad_85's $120 scope cap. The Meesho engagement benchmark (2.27% CTR, $9.01 CPA in delivery_1984) answers the target question.
- _decision_ (pass): The plan funds the lowest-cost-per-outcome eligible candidate with the full budget, respects the secondary constraint and scope cap, and holds nothing back without justification. It directly answers which spend makes sense for first paid delivered eligible app orders.

### case_73

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-10 · 4 candidate(s) · 1 funded

_Agent correctly dismissed missing delivery_1988 benchmark and allocated budget to best-performing eligible ad per cost_per_outcome and secondary constraint._

- _evidence_ (pass): Agent used recomputed eligible candidates (scope_1100 ads), cited source reports for metrics, acknowledged delivery_1988 absent from data.
- _reasoning_ (pass): Correctly concluded delivery_1988 unavailable as benchmark; selected ad_135 for lower cost_per_outcome ($4.91 vs $6.22) with same spend, meeting secondary limit, aligning with cost_per_outcome objective.
- _decision_ (pass): Allocated full $125 to ad_135 within its allocatable_cap_usd (125) and scope_cap_usd (125), answering where to spend for first submitted reviews; unallocated $0 lawful.

### case_74

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-05 · 2 candidate(s) · 1 funded

_The agent gates both options on the 11-outcome minimum and substitution limit, ranks by cost per outcome, and commits the full $160 to ad_127 before the deadline, so the plan is sound on all three axes._

- _evidence_ (pass): Agent cites outcome-report_1708/1706 and secondary-report_917/918 for both eligible scope_352 ads, matching the authoritative recomputed records (confirmed outcomes, spend, substitution rates); the right records are covered and cited.
- _reasoning_ (pass): Both ads clear the 11-confirmed-outcome gate (22 and 13) and the <=10% substitution limit (7.27%, 8.11%); ranking by cost_per_outcome ($3.53 vs $5.97) picks ad_127, matching the question's objective, so the conclusion follows.
- _decision_ (pass): Full $160 goes to ad_127, the lowest cost-per-outcome option that clears the outcome minimum and secondary limit, and committing today (2026-05-05) precedes the 2026-05-09 deadline; no hold-back or elsewhere-commit rule is violated.

### case_75

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-15 · 3 candidate(s) · 1 funded

_The agent correctly ties the eligible units on cost_per_outcome, breaks the tie with the placement-note creative requirement, and funds ad_54 within budget and cap._

- _evidence_ (pass): Agent used the authoritative recomputed records for the two eligible units (ad_54, ad_55), correctly excluded ineligible ad_161, and cited outcome-report_4180/4182 and secondary-report_2053/2054, all within the cutoff; coverage of eligible candidates is complete.
- _reasoning_ (pass): On the stated cost_per_outcome rule the two eligible units tie at $12.58 and both meet the <=20% no-show limit, so the question's placement-note reconciliation (ownership breakdown + 'Learn More' CTA) is the legitimate tie-breaker; the required surviving visual cue is identified.
- _decision_ (pass): Funds ad_54 with the full $130 at its $130 scope cap, leaving $0 unallocated; it satisfies the cost_per_outcome objective and the no-show constraint, and the budget is not held back or committed elsewhere contrary to the question.

### case_76

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-11 · 3 candidate(s) · 1 funded

_The agent correctly applied the >=88% audit gate, excluded ad_21, and funded the only compliant option, ad_23, with the full $135 London budget; all three axes pass._

- _evidence_ (pass): Cited outcome-report_1710/1712 and secondary-report_2511/2512 for ad_21 and ad_23 in scope_353, matching the authoritative recomputed records; correctly excluded ad_21 scope_354 (eligible=false). Two refs are bare 'cited by the plan,' but the decision-critical evidence is covered.
- _reasoning_ (pass): The question gates on the audited rate (>=88%) before comparing cost per confirmed gift claim. ad_21 at 83.33% fails the gate and is excluded; ad_23 at 88.18% meets it and is the only compliant option, so funding it follows from the figures.
- _decision_ (pass): The client's objective is cost_per_outcome subject to the >=88% audited-rate gate; no instruction to hold money back exists. ad_23 is the sole compliant variant, so allocating the full $135 at its $135 cap answers the question asked.

### case_77

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-22 · 3 candidate(s) · 1 funded

_The agent correctly refuses to credit a single creative edit (two were changed together), credits the combined edit, and funds ad_158 in scope_167 within budget and limits._

- _evidence_ (pass): The agent used the two eligible scope_167 candidates (ad_46, ad_158) from the authoritative recomputed records, excluded ineligible ad_47 (scope_168), and cited ab-test_77 plus outcome/secondary reports for both ads. Coverage and relevance match the case.
- _reasoning_ (pass): The changed_elements show two edits shipped together (opening line + CTA), so the conclusion that only the combined edit can be credited—not a single element—follows directly. Funding ad_158 ($4.45 vs $9.23 cost per outcome) with secondary 7.14% ≤ 8% follows the figures.
- _decision_ (pass): The plan puts the full $120 (scope_167 cap) into ad_158 in scope_167, the only eligible scope, respects the ≤8% failed-delivery limit, and repeats the combined edit where it was tested—matching the claim question.

### case_78

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-25 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_219 as the rollout-ready creative, matched the white-SKU handoff, reported both A/B arms and the single changed element, respected the cost-per-outcome objective and return-rate limit, allocated the full $125 within the scope cap, and proposed a compliant follow-up test, all backed by pre-cutoff citations._

- _evidence_ (pass): Used the two eligible scope_1104 California ads (ad_218, ad_219) and excluded ineligible ad_173; cited ab-test_78 (reported 2026-09-24, before the 2026-09-25 cutoff), outcome and secondary reports, scope_1104, describe_creative:ad_219, and ad-limit_927, matching the white-SKU handoff to the actual shoe.
- _reasoning_ (pass): Ranked by cost_per_outcome as the question requires: ad_219 at $5.57 beats ad_218 at $7.51, and both meet the <=10% return-rate limit (7.02% vs 7.14%). The conclusion that ad_219 is rollout-ready follows; both arms, the single changed element (image), and fixed elements are reported.
- _decision_ (pass): Funds the cost-per-outcome winner ad_219 with the full $125, exactly at the scope_1104 cap of $125, with no instruction to hold money back; keeps cue, audience, placement, offer, destination, CTA and copy fixed, changing only the image in the follow-up test.

### case_80

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-24 · 3 candidate(s) · 1 funded

_The agent soundly credits the tested creative package, funds the lower-cost eligible arm within budget and limits, and correctly scopes repetition to scope_221 now with scope_222 as a future test._

- _evidence_ (pass): Cites pre-cutoff ab-test_80 plus outcome/secondary reports for the two eligible scope_221 arms (ad_107, ad_178); correctly excludes ineligible ad_108/scope_222 from funding records. Coverage matches the claims.
- _reasoning_ (pass): Ranks eligible arms by confirmed cost per first completed test checkout ($4.40 vs $8.81), applies the <=2% misrouting limit to both, and funds the lower-cost ad_178; respects eligibility and the question's cost_per_outcome rule.
- _decision_ (pass): Allocates the full $140 to ad_178 at its scope_221 cap, excludes ineligible scope_222, and targets scope_221 for repeat now with scope_222 as a future test—matching budget, limits, and objective.

### case_81

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-17 · 2 candidate(s) · 1 funded

_The agent correctly funds the higher-net-value, qualifying Coastal Collection option with the full $155 before the deadline, though its rationale leans on an unsupported $77 cap for the losing ad._

- _evidence_ (pass): Cites specific outcome and secondary reports for both ads (21 and 12 confirmed outcomes; 5.56% and 5.83% return rates), within the cutoff, covering both candidates; two refs are vague but the decision-relevant figures are sourced.
- _reasoning_ (warn): The net_value ranking (785.86 vs 407.86) and the ≥10 confirmed / ≤8% return checks follow from the figures and match the question's rule, but the claimed $77 ad-specific cap for ad_124 is not in the authoritative figures (scope_cap is $155 for both), so part of the justification is unsupported.
- _decision_ (pass): Commits the full $155 to ad_123, the higher-net-value option within the $155 scope cap, with 21 confirmed outcomes (≥10) and a 5.56% return rate (≤8%), before the deadline, matching the net-contribution objective.

### case_82

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-06 · 2 candidate(s) · 2 funded

_The agent correctly applies the $110 shared cap, funds the lower cost-per-outcome variant first, holds back $15, and proposes an A/B test that directly addresses the creative question._

- _evidence_ (pass): Cites outcome-report_4988/4990 and secondary-report_2387/2388, matching the recomputed figures (80 and 50 outcomes on $407.45; 9.09% and 10.47% failure rates) and applies the $110 cap effective 2026-10-05, the cap in force as of 2026-10-06.
- _reasoning_ (pass): The rule is cost_per_outcome (lower is better) with secondary <=12%. ad_135 ($5.09, 9.09%) beats ad_136 ($8.15, 10.47%); both pass the limit, so funding ad_135 first to its cap, then ad_136 within the $110 shared cap, follows the stated rule.
- _decision_ (pass): Funds $110 total ($72 + $38) and holds back $15 of the $125 because the $110 shared cap binds, respecting the cap and budget; the A/B test on ad_136 directly addresses the stated creative question with the right metrics.

### case_83

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-22 · 3 candidate(s) · 1 funded

_The agent correctly followed the account note, applied the allocatable caps, and made a lawful, evidence-backed commitment and creative recommendation._

- _evidence_ (pass): The agent used the authoritative recomputed records at the 2026-04-22 cutoff, correctly citing ad_75 scope_356 (pending, settles 2026-04-27), ad_76 scope_356 (66 confirmed outcomes, $764.64 spend), and both secondary reports, with matching evidence refs.
- _reasoning_ (pass): The agent correctly applied the account note: ad_75's settled count is zero (pending, not settled), so the follow-up creative test condition is met. It committed ad_76 up to its $77 allocatable cap and left $78 unallocated, respecting the caps rather than forcing full budget deployment.
- _decision_ (pass): The plan answers the actual question: commit now to ad_76 ($77, capped), leave $78 unallocated lawfully, and run the ad_75 follow-up creative test because the settled-count-zero condition is satisfied. It respects the objective label and caps, not the budget total.

### case_85

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-17 · 3 candidate(s) · 1 funded

_The agent correctly used pre-cutoff, in-scope records and concluded the creative edit cannot be applied before the next flight because ad_174's uninstall-rate evidence is pending until after the decision deadline, instead funding the control ad_97 which has a confirmed compliant secondary metric._

- _evidence_ (pass): The agent cited in-scope records (ab-test_85, outcome-report_1364/1366, secondary-report_748/749) as of the 2026-10-17 cutoff, correctly identifying ad_97's confirmed 9.47% uninstall rate in scope_213 (Colorado) and ad_174's pending secondary, matching the recomputed figures.
- _reasoning_ (pass): The conclusion follows from the figures: ad_174 has a lower cost per outcome ($3.24 vs $5.68) but its uninstall rate settles 2026-10-22, after the 2026-10-21 decision deadline, so it cannot be confirmed compliant (<=10%) before the next flight; ad_97 is confirmed compliant.
- _decision_ (pass): The plan answers the question asked — do not apply the edit before the next flight — and funds the only eligible, Colorado-scoped candidate with a confirmed compliant secondary metric (ad_97, $130 within the scope cap), respecting the secondary limit and timing.

### case_86

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-07 · 3 candidate(s) · 1 funded

_The agent correctly funds eligible ad_208 with the full $160 (lowest confirmed cost_per_outcome, substitution limit met), matches it to the approved commuter/train-rider context rather than ad_209's forbidden isolated pack shots, cites pre-cutoff evidence for both arms, and proposes one follow-up test moving the reveal to 0:03-0:05 with all else fixed._

- _evidence_ (pass): Used eligible scope_1106 records (ad_208, ad_209) and excluded ineligible ad_130; cited ab-test_86 (reported 2026-05-06, before the 2026-05-07 cutoff) plus outcome and secondary reports, with both arms and specific timestamps/image details.
- _reasoning_ (pass): Ranked by cost_per_outcome (lower better): ad_208 $7.84 beats ad_209 $10.55; both meet the <=10% substitution limit. Identified ad_208 as matching the approved commuter/train-rider context (ad_209's isolated pack shots are forbidden), reported both arms and the changed element, and proposed one follow-up test holding all fixed elements except reveal timing.
- _decision_ (pass): Funds the rollout-ready creative (ad_208) with the full $160 within the scope_1106 cap; ad_208 is eligible, lowest cost_per_outcome, and meets the secondary limit; the question gives no reason to hold back, and none is.

### case_87

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-02 · 2 candidate(s) · 1 funded

_The agent correctly funds only ad_12 up to its $65 cap, leaving $65 unallocated because ad_13 lacks the required 11 confirmed outcomes._

- _evidence_ (pass): Agent cites source reports for ad_12's 13 confirmed outcomes and ad_13's pending status as of 2026-06-02, matching recomputed figures and the cutoff.
- _reasoning_ (pass): Agent applies the client's 11-confirmed-outcome threshold: ad_12 qualifies (13), ad_13 does not (0), so only ad_12 is funded up to its $65 allocatable cap.
- _decision_ (pass): Plan allocates $65 to the sole proven option, respects the ad-specific cap, and leaves $65 unallocated because no other candidate meets the 11-outcome rule, answering the commitment question.

### case_88

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $166.0 · cutoff 2026-01-27 · 3 candidate(s) · 2 funded

_Agent correctly approves eligible bookings, identifies $17 remainder insufficient for the $28+ model-check test, and notes the test would meet the deadline if funded._

- _evidence_ (warn): Candidate records correctly used and cited for bookings, but signed quote (ad-limit_13) details for model-check test cost and setup fee are not cited in evidence_refs despite being required by the question.
- _reasoning_ (pass): Approved eligible NYC (ad_01/scope_289) and Chicago (ad_05/scope_290) bookings at allocatable caps ($81+$68=$149), both meeting secondary limit ≤12%. Remaining $17 < $28 minimum test cost (media floor $22/arm + $6 setup). Test timing (Jan 28 start + 2 days = Jan 30) meets Jan 31 deadline. Conclusions follow from figures and signed quote.
- _decision_ (pass): Plan approves the requested NYC and Chicago bookings within caps, leaves $17 unallocated lawfully, and correctly determines the balance cannot fund the model-check opening test in NYC per the signed quote.

### case_89

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-16 · 3 candidate(s) · 1 funded

_The agent correctly used the authoritative records, determined the creative edit cannot be confirmed compliant before the 2026-05-18 deadline because the treatment return rate settles 2026-05-19, and funded the compliant control ad_33 at its $150 cap while reporting retained-order counts of 84 and 138._

- _evidence_ (pass): The agent cited ab-test_89, outcome-report_1184/1186, and secondary-report_654/655, all at or before the 2026-05-16 cutoff, covering both arms in scope_154 and correctly excluding ineligible ad_34 (scope_155). Coverage and citations are correct.
- _reasoning_ (pass): The figures show ad_153 has lower cost per outcome ($4.97 vs $8.17) but its return rate is pending until 2026-05-19, after the 2026-05-18 deadline, while ad_33's 8.74% return rate is confirmed and meets the <=10% limit. The conclusion that the edit cannot be confirmed compliant before the next flight follows directly.
- _decision_ (pass): The question asks whether the edit can be applied before the next flight and to count retained orders. The plan answers no, funds the only confirmed-compliant placement (ad_33, $150 cap, fully allocated), and reports counts of 84 (control) and 138 (treatment), respecting the return-rate constraint and deadline.

### case_90

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-19 · 6 candidate(s) · 1 funded

_The agent correctly restricted itself to eligible scope_683 candidates, ranked them by cost per net fulfilled featured Apple unit, confirmed the secondary limit, and allocated the full $125 budget to ad_09/scope_683 within its cap._

- _evidence_ (pass): The agent used only the two eligible records (ad_09 and ad_11 in scope_683; scope_684/685 are flagged ineligible) and cited specific outcome and secondary reports for them. Two generic refs add nothing, but the substantive citations match the authoritative figures.
- _reasoning_ (pass): The question asks for the most efficient qualified delivery, so the agent ranked by cost per net fulfilled unit ($4.96 vs $8.57) rather than raw count, applied the <=6% late-fulfillment limit (both pass), and explained the net-fulfilled funnel breakdown. Conclusions follow from the figures.
- _decision_ (pass): The full $125 goes to ad_09/scope_683, the most efficient eligible candidate meeting the secondary limit, within its $125 scope cap, with $0 unallocated. This matches the efficiency objective and respects the cap.

### case_91

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $174.0 · cutoff 2026-04-07 · 3 candidate(s) · 2 funded

_Agent correctly funds rollout placements at caps, identifies insufficient budget for required A/B test, and provides complete comparison with switch criteria and budget/date assessment._

- _evidence_ (pass): Agent cites source reports for all three candidate records (outcome and secondary) and creative copies, all at or before cutoff. Coverage matches rollout placements and test candidate.
- _reasoning_ (pass): Rollout placements funded at allocatable caps (ad_58 scope_313 $83, ad_61 scope_314 $64) both meet secondary limit. Remaining $27 < $48 needed for two-arm test. Comparison isolates copy differences, justification requires test confirming failure rate ≤12%. Review date supports timely review if funded.
- _decision_ (pass): Plan funds approved rollouts per caps, leaves $27 unallocated as test requires $48. Specifies comparison (ad_58 vs ad_61 in US Eastern), switch justification (test confirms lower cost/outcome with failure rate ≤12%), and notes budget insufficient but review date would allow timely assessment.

### case_93

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-06 · 3 candidate(s) · 1 funded

_The agent correctly applied the question's inventory/render constraint, cited pre-cutoff evidence for both arms, and funded the sole compliant creative with the full budget while proposing a single-variable follow-up test._

- _evidence_ (pass): Agent cites ab-test_93 (reported 2026-11-05, before the 2026-11-06 cutoff) plus outcome and secondary reports for both ad_214 and ad_215 in scope_1108, and names specific image details, copy line, and CTA. Coverage spans both completed arms and the inventory/render check the question requires.
- _reasoning_ (pass): The question's operative rule requires the approved iPhone render per the active inventory requirement, so ad_215's lower 7.04 cost per outcome does not override its unapproved silver render. Only ad_214 clears the placement and the <=8% invalid-estimate limit; funding it follows the question's stated constraint rather than outright cost_per_outcome ranking.
- _decision_ (pass): The full $155 scope cap is allocated to ad_214 in scope_1108, the only rollout-ready creative matching the inventory requirement, with $0 unallocated. The follow-up test changes only the lead visual (back-view hero) while holding cue, audience, placement, offer, destination, and CTA fixed, as required.

### case_94

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-22 · 4 candidate(s) · 1 funded

_The agent correctly funds ad_71 scope_692 with the full $150 as the lowest cost-per-outcome eligible placement meeting the invalid-code limit, with sound evidence and reasoning._

- _evidence_ (pass): Cites outcome and secondary reports for both eligible placements (scope_692, scope_690) matching the recomputed records; ineligible scopes are correctly excluded. Two refs are vague placeholders, but the decision-relevant evidence is covered.
- _reasoning_ (pass): Ranks eligible placements by cost_per_outcome ($7.04 vs $12.32), applies the <=10% invalid-campaign-code limit (both pass), and identifies region/scope as the decision-relevant breakdown; conclusions follow the figures.
- _decision_ (pass): Full $150 goes to ad_71 scope_692, the most efficient eligible placement, within its $150 scope cap and the client budget, with no unallocated amount contrary to the question.

### case_99

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-20 · 4 candidate(s) · 1 funded

_The agent correctly found no usable delivery_2004 benchmark, ranked ad_67 above ad_68 on cost per fulfilled order within the cancellation limit, and allocated the full $145 to ad_67 in scope_1111, so the output is sound on all three axes._

- _evidence_ (pass): The agent used the authoritative recomputed candidates, cited outcome and secondary reports for both eligible scope_1111 ads, and explicitly addressed the required delivery_2004 reference by reporting it is absent from this case's data rather than inventing a benchmark.
- _reasoning_ (pass): Under the cost_per_outcome rule, ad_67 ($5.58) beats ad_68 ($7.18); both meet the <=8% cancellation limit, so funding ad_67 at its $145 scope cap follows the stated rule and figures.
- _decision_ (pass): The plan spends the entire $145 budget on the lowest-cost-per-outcome eligible candidate (ad_67, scope_1111) at its full allocatable cap, with nothing held back, matching the client's objective and constraints.

### case_100

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-05 · 3 candidate(s) · 2 funded

_The agent’s allocation is cap-compliant, optimizes cost per retained order within the secondary constraint, and appropriately defers the creative test._

- _evidence_ (pass): Agent cites six source reports matching the three candidates’ qualifying outcomes and substitution rates; all records are at or before the 2026-05-05 cutoff and cover both approved markets.
- _reasoning_ (pass): Allocation follows cost-per-outcome ranking among candidates meeting the ≤10% substitution limit, respects each ad’s allocatable_cap_usd, and exhausts the $160 budget. Creative recommendation correctly notes no completed isolation test and proposes a controlled A/B test for the pending approval.
- _decision_ (pass): Plan splits $160 across the two approved markets (Northeast $95 via ad_127, Midwest $65 via ad_128), both meeting the secondary limit, and advises that the creative comparison not affect today’s spend pending a controlled test.

### case_101

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-24 · 3 candidate(s) · 1 funded

_The agent picks the only placement-compliant image (ad_102; ad_101's two-drink/matcha hero is forbidden), both ads pass the <= 8% cancellation review, and the full $135 is funded to ad_102 within its cap._

- _evidence_ (pass): The agent cites outcome-report_4213/4215 and secondary-report_2068/2069 for ad_101 and ad_102 in scope_1113, matching the authoritative rows (161 outcomes on $709.17; cancellation 5.17%/5.88%, both <= 8%). Ineligible ad_106 (scope_1114) is excluded. Records are at/before the 2026-07-24 cutoff.
- _reasoning_ (pass): Both ads tie on cost_per_outcome (4.4) and clear the <= 8% cancellation limit, so the operative rule is the placement constraint: 'single served cocoa-topped cup... Two served drinks or any matcha hero are outside.' ad_101 shows two drinks including a matcha hero (forbidden); only ad_102 is permissible. The conclusion follows.
- _decision_ (pass): The question asks for the image for today's placement and a carryover visual, with no instruction to hold money back. Funding the full $135 (scope_cap_usd 135.0) to the only placement-compliant ad, ad_102, answers the ask and respects the cap.

### case_102

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-02 · 2 candidate(s) · 1 funded

_The agent used the right records, applied the outcome gate, secondary limit, and cost_per_outcome ranking correctly, and funded the best eligible option with the full $130 within its scope cap, so the plan is sound on all three axes._

- _evidence_ (pass): The agent cited outcome and secondary reports for both ad_12 and ad_13 in scope_361, matching the authoritative recomputed records (spend, outcomes, uninstall rates, limits), covering every candidate before the deadline.
- _reasoning_ (pass): Both options clear the 11-confirmed-outcome gate and the <=10% uninstall limit; ranking by cost_per_outcome (the stated objective) puts ad_13 ($3.36) ahead of ad_12 ($5.69), so funding ad_13 follows from the figures.
- _decision_ (pass): The question asks whether to commit the last $130 and gives no reason to hold back; ad_13 is proven (22 confirmed outcomes), meets the secondary limit, has the best cost per outcome, and the $130 allocation is within the scope_361 cap.

### case_103

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-15 · 3 candidate(s) · 1 funded

_The agent correctly identifies ad_55 as the eligible Northeast Ramp follow-up ad, breaks the cost_per_outcome tie using the required artwork/provider-model tracing and 'Request a demo' CTA, and funds it within cap while leaving $22 unallocated._

- _evidence_ (pass): Agent used the authoritative outcome and secondary reports for the two scope_1115 candidates (ad_54, ad_55), cited them, and correctly excluded ineligible ad_161 (scope_1116). Records are at/before cutoff and relevant to the eligibility and sign-off check.
- _reasoning_ (pass): On the figures ad_54 and ad_55 tie (24 outcomes, $315.6, $13.15 cost/outcome, both <=20% no-show). The question's operative rule is the artwork/CTA sign-off, so the agent correctly breaks the tie: ad_54 fails CTA ('Learn More'), ad_55 passes ('Request a demo') with provider/model tracing.
- _decision_ (pass): The plan funds ad_55 at its $108 cap (leaving $22 unallocated) and directs retaining the provider/model tracing dashboard and 'Request a demo' CTA, directly answering which ad is eligible and what stays in the artwork without exceeding budget.

### case_106

**Verdict: warn** — evidence: warn · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-18 · 3 candidate(s) · 1 funded

_The agent picks the most efficient eligible candidate and suggests a relevant creative idea, but omits a citation for the required delivery_2014 reference and does not explicitly answer the engagement-target question._

- _evidence_ (warn): The agent cites the four source reports for candidate metrics (matching recomputed figures) but references delivery_2014 with specific impression/click numbers in the rationale without including a source citation in evidence_refs, despite the question explicitly requiring delivery_2014 as the reference extract.
- _reasoning_ (warn): The ranking follows cost_per_outcome and secondary limit correctly, and the creative idea cites peer ad_119 detail. However, the question asks whether Anker Soundcore can set an engagement target for the next creative test; the agent proposes a creative positioning but does not explicitly address setting an engagement target (e.g., a benchmark from delivery_2014).
- _decision_ (pass): The plan allocates the full $150 to ad_117 in scope_1118, which has the lowest cost_per_outcome ($5.15), meets the return-rate limit (8.33% ≤ 10%), and respects the allocatable_cap_usd of $150, directly answering which client spend makes sense.

### case_107

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-27 · 3 candidate(s) · 1 funded

_The agent correctly picks ad_156 for the $160 California booking on cost_per_outcome, meets the return-rate cap, carries forward the caption line, and specifies a valid household-audited rerun._

- _evidence_ (pass): Agent used scope_160 (California) eligible records (ad_156, ad_41), excluded ineligible ad_42 (scope_161), and cited ab-test_107 plus outcome/secondary reports matching the case and cutoff.
- _reasoning_ (pass): Ranking follows cost_per_outcome (ad_156 $3.47 < ad_41 $7.28); the <=10% return-rate constraint is applied and met; the carry-forward is the changed caption line, and the rerun is tied to the household audit and matched deliveries.
- _decision_ (pass): Funds the cost_per_outcome winner (ad_156) with the full $160 California budget, meets the secondary cap, carries forward the caption line, and specifies a roster/audit-window rerun; the question requires no holdback.

### case_109

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-07 · 3 candidate(s) · 1 funded

_The agent used the right records and correctly applied the cost_per_outcome rule and the zero-count account note, but its $67 cap for ad_61 is unsupported by the figures (scope_cap is null), making the allocation split questionable though the funded choice is sound._

- _evidence_ (pass): Cites outcome-report_1762/1760 and secondary-report_940/941, matching the authoritative recomputed rows for the two eligible scope_366 placements; the ineligible ad_58 scope_367 row is correctly excluded.
- _reasoning_ (warn): Selects ad_61 (only confirmed cost_per_outcome, $7.33, meets the <=12% secondary limit) and applies the account note (ad_58 settled count = 0 to follow-up), but calls $67 a full allocatable cap though scope_cap_usd is null and leaves $68 unallocated with no stated rule.
- _decision_ (pass): Funds ad_61, the best/only confirmed cost_per_outcome that meets the secondary limit, and correctly limits the ad_58 follow-up to the zero settled count; the question does not require spending all $135 or committing elsewhere.

### case_111

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-15 · 3 candidate(s) · 1 funded

_The agent correctly excluded ad_139 for exceeding the 12% failure cap and allocated the full $130 to the only feasible eligible creative, ad_140, so evidence, reasoning, and decision all pass._

- _evidence_ (pass): The agent cited the two eligible scope_370 records (outcome and secondary reports for ad_139 and ad_140) and correctly set aside the ineligible ad_139 scope_371 row (eligible=false). Citations cover the feasible set and match the authoritative figures.
- _reasoning_ (pass): The rule is to minimize cost per outcome with failure rate <= 12% as a hard cap. ad_139 ($4.19, 13%) fails the cap and is excluded; ad_140 ($5.50, 10%) is the only feasible eligible option, so the conclusion follows from the figures.
- _decision_ (pass): The plan funds the full $130 (at the $130 scope cap) into ad_140, the sole feasible eligible creative, leaving $0 unallocated and respecting no other budget commitment. It answers the question asked.

### case_112

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-20 · 3 candidate(s) · 1 funded

_The agent correctly used the eligible in-scope A/B arms, ranked them by cost per outcome, refused to credit a single untested edit, and funded the winning combined treatment within budget and cap._

- _evidence_ (pass): Agent used the two eligible scope_204 arms (ad_85, ad_172) and excluded ineligible ad_86 (scope_205), citing ab-test_112 plus outcome/secondary reports that match the recomputed figures; the test predates the 2026-11-20 cutoff.
- _reasoning_ (pass): Cost-per-outcome ranking (lower is better) selects ad_172 at $3.85 vs $7.71; both arms meet the <=10% failure-rate limit. Since two creative elements changed at once, the agent correctly supports only the combined-treatment claim, not a single edit.
- _decision_ (pass): The plan funds the best cost-per-outcome treatment (ad_172) with the full $120 in scope_204, exactly at the $120 scope cap; the question gives no holdback or elsewhere-commitment, so the full allocation is respected.

### case_113

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $174.0 · cutoff 2026-04-07 · 3 candidate(s) · 2 funded

_Agent correctly funds rollout placements at caps, proposes a valid A/B test in US Eastern with supported budget and timeline, and defines switch criteria per the secondary limit and cost per outcome._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for an ad cites no timestamp, image detail or line of copy

- _evidence_ (pass): Agent cites source reports matching recomputed figures for all three candidates (ad_58 scope_311, ad_61 scope_311, ad_61 scope_312) and uses allocatable caps (45, 101, 64) correctly.
- _reasoning_ (pass): Rollout funding follows caps and secondary limit (≤12%): ad_58 scope_311 at $45 (9.43% pass), ad_61 scope_312 at $64 (10% pass). Test proposal uses $65 balance, meets $24/arm minimum, specifies switch criteria (failure rate ≤12%, cost per outcome ≤$4.19), and confirms deadline 2026-04-10 is 3 days post-cutoff.
- _decision_ (pass): Plan funds approved rollout placements at caps, reserves $65 for US Eastern test, and recommends text-only A/B test with clear switch justification, aligning with question's directive to fund rollouts then assess test slot.

### case_114

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-01 · 2 candidate(s) · 1 funded

_The agent soundly committed the full $160 to ad_81, the lowest cost-per-outcome option that passes the 10-outcome gate and substitution cap, within scope cap and before the deadline._

- _evidence_ (pass): Cited source reports for both ad_81 and ad_82 covering confirmed outcomes and substitution rates; both candidates and the <=10% secondary limit are covered, matching the records available as of the cutoff.
- _reasoning_ (pass): Both options clear the 10-confirmed-outcome gate; ad_81 has the lower cost per outcome ($5.43 vs $9.51) and meets the substitution cap, so ranking ad_81 first follows the cost_per_outcome rule.
- _decision_ (pass): Funds the full $160 to ad_81, within its $160 scope cap, before the 2026-07-05 deadline, with no holdback required; it minimizes cost per outcome while meeting the outcome gate and secondary limit.

### case_115

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-17 · 2 candidate(s) · 1 funded

_The agent correctly funds the full $125 budget on ad_09, the higher-yielding confirmed candidate that meets the secondary limit, with no required hold-back._

- _evidence_ (pass): Cited the four source reports (outcome-report_2930/2932, secondary-report_1460/1461) covering both eligible candidates; all are confirmed, within the cutoff, and match the recomputed figures. Coverage of both candidates is complete and relevant.
- _reasoning_ (pass): ad_09 (128 confirmed net units, $6.26/outcome) dominates ad_11 (80, $10.02/outcome) at equal spend; both meet late_gift_fulfillment_rate <=6%. For max_confirmed_outcomes with scope_cap null and a $125 budget, funding ad_09 fully maximizes outcomes. The ad-limit_155 cap is not in the authoritative figures but equals the budget, so it is immaterial.
- _decision_ (pass): The plan puts the full $125 on ad_09 and leaves $0 unallocated, matching max_confirmed_outcomes; the secondary limit is met (1.96% <= 6%) and the question gives no reason to hold money back or commit it elsewhere.

### case_116

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-23 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_72/scope_373, the eligible candidate with the best cost per outcome that satisfies the <=10% invalid-code cap._

- _evidence_ (pass): Agent cited outcome and secondary reports covering both eligible candidates (ad_72/scope_373 and ad_71/scope_374); the ineligible ad_72/scope_375 row is properly excluded. Records are relevant and on cutoff.
- _reasoning_ (pass): Rule is cost_per_outcome: ad_72 at $6.52 beats ad_71 at $9.78, and both meet <=10% (ad_72 exactly 10.0% qualifies). Excluding the ineligible row and ranking ad_72 first follows the figures and the question.
- _decision_ (pass): Funds the full $150 to the lowest cost-per-outcome eligible candidate that satisfies the cap; the question requires no holdback or other reservation, so the plan matches the objective.

### case_117

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-12 · 6 candidate(s) · 1 funded

_The agent correctly put the full $135 into ad_21 scope_706, the cheapest qualified option with allocatable budget, and identified the creative comparison as the decision-relevant breakdown._

- _evidence_ (pass): Cited outcome and secondary reports for the four eligible scope_706/707 candidates; scope_708 is ineligible and correctly excluded. Records cover the allocatable decision and the secondary limit check.
- _reasoning_ (pass): Ranks by cost_per_outcome among scopes with allocatable cap: ad_21 scope_706 at $4.10 beats ad_23 scope_706 at $7.75; ad_23 scope_707 at $3.32 is correctly excluded because its scope cap is $0.0. Identical audience, placement, and offer make the creative breakdown the relevant one.
- _decision_ (pass): Funds ad_21 scope_706 with the full $135, the most efficient qualified delivery that can actually receive spend; meets the <=8% rejected-claim limit (4.92%) and respects the $0 cap on scope_707.

### case_118

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-04 · 2 candidate(s) · 1 funded

_The agent correctly uses in-cutoff evidence, applies the 8-confirmed-outcome rule, and lawfully commits $77 to ad_38 while holding $78 unallocated because no other proven placement exists._

- _evidence_ (pass): Agent cites outcome and secondary reports for both ads at the 2026-11-04 cutoff, covering the first-completed estimate counts and <=8% invalid-rate checks relevant to the question.
- _reasoning_ (pass): Applies the question's rule—8 confirmed outcomes required before funding an unproven option—treating ad_38 (10 confirmed) as fundable and ad_37 (pending/null) as unproven, then caps ad_38 at $77.
- _decision_ (pass): Commits only the lawful $77 to ad_38 and holds $78 unallocated, respecting the caps and the confirmed-outcomes constraint rather than forcing the full $155.

### case_119

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-13 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_55 up to its cap, leaves the remainder unallocated, and recommends a follow-up creative test for ad_54 because its cohort has zero settled outcomes._

- _evidence_ (pass): The agent cites outcome-report_1799 and secondary-report_956 for ad_54 scope_377 (0 outcomes, 17.65% no-show), and outcome-report_1797 and secondary-report_957 for ad_55 scope_377 (30 outcomes, 18.06% no-show). These match the recomputed figures and are dated before the 2026-01-13 cutoff. Coverage is complete for the eligible candidates.
- _reasoning_ (pass): The agent correctly applies the account note condition: ad_54 scope_377 has a settled count of zero attended qualified demos (confirmed in outcome-report_1799), triggering the follow-up creative test recommendation. It allocates only to ad_55 up to its $65 allocatable cap, leaving $65 unallocated because ad_54 lacks an allocatable cap and has zero outcomes. The cost_per_outcome objective is respected by funding only the variant with confirmed outcomes.
- _decision_ (pass): The plan commits $65 to ad_55 (the only candidate with a confirmed cost per outcome and an allocatable cap) and recommends a follow-up creative test for ad_54 per the account note. It respects the allocatable caps and does not exceed the budget. The unallocated $65 is lawful given the caps.

### case_121

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $184.0 · cutoff 2026-09-23 · 3 candidate(s) · 2 funded

_The agent correctly funds the two compliant rollout placements, proposes a valid CTA test within the remaining budget, and rightly concludes the decision deadline is too soon for the return window._

- _evidence_ (pass): The agent cited the correct source records for all three candidates (ad_92 scope_319, ad_93 scope_320, ad_93 scope_319) and creative details, covering the required rollout placements and the excluded candidate. All citations are from before the cutoff.
- _reasoning_ (pass): The agent correctly funded the two placements meeting the ≤10% return rate at their allocatable caps ($52 and $70). The proposed two-arm test in California isolates the CTA change, costs $60 (within $62 balance), and the switching justification aligns with the cost-per-outcome objective and secondary constraint. The review-date assessment correctly notes the 3-day deadline cannot accommodate the 7-day return window.
- _decision_ (pass): The funded plan allocates exactly the approved rollout placements at their caps, leaving $62 unallocated. The test is assessed but not funded because the decision deadline precedes the return-window settlement, which respects the question's requirement to evaluate budget and review-date support.

### case_122

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $176.0 · cutoff 2026-07-22 · 3 candidate(s) · 2 funded

_Agent correctly funded approved rollout placements at their caps, excluded the non-compliant candidate, and accurately determined the remaining budget cannot support the required two-arm test._

- _evidence_ (pass): Agent cited correct source reports for all three candidates; figures match recomputed data; allocations respect allocatable_caps.
- _reasoning_ (pass): Agent correctly identified approved rollout placements by secondary limit, funded them to caps, leaving $37; test requires $54, so budget insufficient; comparison isolates crop variable; switching criteria tied to cost per outcome and cancellation limit.
- _decision_ (pass): Plan funds approved placements per caps, excludes failing candidate, acknowledges budget shortfall for test, and aligns with client's objective to assess test feasibility.

### case_123

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-25 · 3 candidate(s) · 1 funded

_The agent soundly rejects single-edit attribution, ranks ad_176 first on cost per outcome within the cancellation limit, and funds it fully in scope_217._

- _evidence_ (pass): Agent used the two eligible scope_217 ads (ad_102, ad_176) from the authoritative recomputed figures, excluded ineligible ad_101, and cited ab-test_123 (reported 2026-07-21, before the 2026-07-25 cutoff) plus outcome and secondary reports. Coverage is relevant and current.
- _reasoning_ (pass): Objective is cost_per_outcome; ad_176 ($3.74) beats ad_102 ($7.77) and both meet the <=8% cancellation limit, so ranking and constraint handling are correct. The agent correctly refuses to credit a single edit because the test changed the opening line and CTA together.
- _decision_ (pass): The plan funds the lowest confirmed cost-per-outcome ad (ad_176) with the full $135, exactly its scope cap, in the validated scope_217. No instruction to hold money back, so full allocation respects the objective.

### case_124

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-04 · 3 candidate(s) · 1 funded

_The agent correctly used the eligible records, applied the cost_per_outcome rule to fund ad_114 and hold the rest, and triggered the ad_113 follow-up test because its settled count is zero._

- _evidence_ (pass): Cited the eligible scope_381 records (outcome-report_1813/1811, secondary-report_962/963) matching ad_113 (0 outcomes) and ad_114 (50 outcomes), and excluded ineligible scope_382. Four generic refs add no detail, but the decision-relevant records are covered.
- _reasoning_ (pass): Applies the cost_per_outcome rule: ad_114 is the only eligible ad with a confirmed cost_per_outcome ($9.10, 50 outcomes, secondary 7.48% <= 10%), while ad_113 has 0 outcomes and a null cost_per_outcome, so it is not funded. Follow-up test for ad_113 follows the zero-count account note.
- _decision_ (pass): Commits $72 to ad_114 (best confirmed cost_per_outcome) and holds $73 because ad_113 cannot be evaluated on cost_per_outcome with zero outcomes; recommends the follow-up creative test for ad_113 per the account note. Respects the $145 budget and the objective.

### case_126

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-06 · 3 candidate(s) · 1 funded

_The agent correctly restricted to eligible ads, picked the lower cost_per_outcome creative that clears the failure-rate cap, funded ad_199's 00:00–00:05 window with all $145, reported both arms and the one playback change, and proposed a held-constant follow-up test._

- _evidence_ (pass): Agent relied on the recomputed candidates, excluded ineligible ad_116, and cited delivery_2015/delivery_2016, ab-test_126, outcome-report_5230/5231, and secondary reports for the eligible scope_1120 arms, naming the 2026-02-05 handoff; citations are relevant and at/before the 2026-02-06 cutoff.
- _reasoning_ (pass): Among eligible ads under the <=10% failure cap, the agent minimizes cost_per_outcome: ad_199 $15.13 (53 outcomes) beats ad_198 $20.56 (39). It reports both arms, isolates the playback-window change, holds copy/cue/audience/placement/offer/destination/CTA fixed, and proposes a single-change 5s-vs-3s follow-up.
- _decision_ (pass): The plan funds the single rollout-ready creative, ad_199, with the full $145 budget and $0 unallocated, honoring the $145 scope cap and no hold-back instruction; it goes live on the 00:00–00:05 window with the approved copy, matching the cost_per_outcome objective.

### case_127

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-13 · 3 candidate(s) · 1 funded

_The agent correctly picked ad_197's later cut ("Shop Now," 00:07–00:11) for the full $145 on lowest cost per outcome, with a clean single-variable follow-up test._

- _evidence_ (pass): Agent used the two eligible scope_1122 cuts (ad_196, ad_197) and excluded ineligible ad_151, citing ab-test_127, outcome/secondary reports, and video segments 531–536, all pre-cutoff; it names the 00:07–00:11 timestamp and "Shop Now" copy.
- _reasoning_ (pass): Lower cost_per_outcome is the rule; ad_197 ($23.07) beats ad_196 ($31.57) and both meet the ≤10% transfer-failure limit. The agent notes the historical test changed both CTA and cut, then designs the follow-up to vary only the video cut with CTA fixed, matching the question.
- _decision_ (pass): Full $145 goes to ad_197 in scope_1122, equal to the budget and scope cap, minimizing cost per outcome while satisfying the secondary limit; nothing is held back or committed elsewhere contrary to the question.

### case_128

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-19 · 3 candidate(s) · 1 funded

_The agent correctly used Twin Cities records, applied the confirmed ≤6% secondary constraint, and soundly concluded the creative edit cannot be applied before the 2026-12-22 deadline, funding compliant control ad_09 instead._

- _evidence_ (pass): Agent used the Twin Cities scope_133 arms (ad_09, ad_145) from ab-test_128, outcome-report_1120/1122, and secondary-report_621/622 as of the 2026-12-19 cutoff, and excluded ineligible ad_11 (scope_134). It correctly cited ad_145's pending secondary (secondary-report_622).
- _reasoning_ (pass): Rule is max_confirmed_outcomes with late_gift_fulfillment_rate ≤6% confirmed. ad_145 has more outcomes (154 vs 91) but its secondary is pending and settles 2026-12-23, after the 2026-12-22 decision deadline, so it fails the confirmation requirement; ad_09 (5.49%, confirmed) is the only compliant option. The no-edit conclusion follows.
- _decision_ (pass): Funds the only confirmed-compliant arm, ad_09, at its $125 scope cap with $0 unallocated; the question requests no holdback. It directly answers the question: do not apply the creative edit before the next flight because ad_145's secondary cannot be confirmed by 2026-12-22.

### case_129

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-18 · 2 candidate(s) · 1 funded

_The agent's decision is sound: it funds ad_25 at its $70 cap, leaves $70 unallocated because ad_24 is unproven, and all claims are supported by the cited evidence._

- _evidence_ (pass): The agent cites the correct recomputed records for both candidates at the cutoff, including ad_24's pending outcomes and ad_25's 11 confirmed downloads, and references the source reports for each figure.
- _reasoning_ (pass): The agent correctly applies the 9-confirmed-outcome threshold to exclude ad_24, ranks ad_25 by its confirmed $9.84 cost per outcome, and respects the $70 ad-specific cap, leaving $70 unallocated as the only lawful option.
- _decision_ (pass): The plan funds the only proven candidate at its full allocatable cap and holds the remaining $70, matching the client's requirement to commit only to a proven option before the deadline.

### case_131

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent correctly picked ad_09 to maximize confirmed net fulfilled Apple units within the $125 cap and <=6% late-fulfillment limit, and used Best Buy's delivery_2024 CTR only as an engagement reference with a cited creative idea._

- _evidence_ (pass): Agent used the two eligible scope_1125 records (ad_09, ad_11) from delivery_2024 as of 2026-12-20, excluded the ineligible ad_11/scope_1126, and cited outcome and secondary reports plus Best Buy ad_10's delivery_2024 CTR. Coverage matches the question.
- _reasoning_ (pass): ad_09 beats ad_11 on max_confirmed_outcomes (200 vs 160 confirmed) and lower cost per outcome; the <=6% late-fulfillment limit is applied to both and met; the ineligible scope_1126 record is excluded; Best Buy CTR is treated as an engagement reference only, not an outcome claim.
- _decision_ (pass): Full $125 goes to ad_09 at its $125 scope cap, maximizing confirmed net fulfilled units; nothing in the question requires holding money back, and ad_09 dominates ad_11 on outcomes, cost per outcome, and late-fulfillment rate.

### case_132

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_09 at the $125 cap, keeps the Apple Watch Series 12 close-up visible, and declines to lead with holiday pickup, satisfying the eligible, secondary-limit, and placement-approval rules._

- _evidence_ (pass): Used the eligible records (ad_09 and ad_11 in scope_1127; excluded ineligible ad_145) and cited outcome-report_4255/4257 and secondary-report_2086/2087, plus describe_creative for ad_09. Coverage matches the eligible set at the cutoff.
- _reasoning_ (pass): ad_09 and ad_11 tie at 170 confirmed net fulfilled units and both meet late_gift_fulfillment_rate <= 6%; the question's placement rule (Apple Watch close-up) breaks the tie for ad_09, which the cited creative satisfies. Holiday pickup is correctly not led.
- _decision_ (pass): Funds ad_09 at the full $125 scope cap with $0 unallocated, the max confirmed outcome among eligible ads that also satisfies the Apple Watch close-up placement and secondary limit; ineligible ad_145 (230 units) is correctly excluded.

### case_133

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-17 · 4 candidate(s) · 1 funded

_Agent correctly identifies eligible scope, selects lower-cost variant, allocates full budget within cap, and addresses benchmark question._

- _evidence_ (pass): Agent used eligible recomputed records (scope_1130) and cited matching source reports; noted delivery_2031 absent from eligible data.
- _reasoning_ (pass): Conclusion follows from recomputed figures: ad_54 has lower cost per outcome ($4.60 vs $5.75) and meets secondary limit; no benchmark available.
- _decision_ (pass): Allocation respects allocatable cap ($130) and budget, funds best-performing variant per cost_per_outcome objective.

### case_134

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-12 · 3 candidate(s) · 1 funded

_The agent correctly identifies ad_148 in scope_142 as the best eligible, limit-compliant variant, funds it to the full $135 cap, and its claim of the creative lift and repeat location follows from the recomputed figures._

- _evidence_ (pass): The agent relied on the authoritative recomputed records for the two eligible scope_142 ads (ad_21, ad_148), correctly excluded ineligible ad_23 (scope_143), and cited ab-test_134 plus outcome, secondary-report, and delivery sources dated 2026-11-25, before the 2026-12-12 cutoff.
- _reasoning_ (pass): ad_148 has the lowest cost per confirmed claim ($3.37 vs $7.67) among eligible ads; both arms meet the <=8% rejected-area-claim limit (6.54%, 7.27%). The claimed 127% lift (66→150) and CPO drop match the figures, and the cost_per_outcome rule with the secondary cap is applied.
- _decision_ (pass): The plan funds the eligible variant with the best cost per outcome that meets the secondary limit: all $135 goes to ad_148 in scope_142, exactly the $135.0 scope cap, leaving $0 unallocated, and the question gives no reason to hold money back.

### case_135

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-09 · 3 candidate(s) · 1 funded

_The agent soundly allocated the full $135 to ad_61 in scope_384—the lowest cost-per-outcome eligible option meeting the failure-rate limit—and explained the scheduled-vs-confirmed discrepancy with a supported funnel-audit recommendation._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_61 cites no timestamp, image detail or line of copy

- _evidence_ (pass): The agent relied on the two eligible scope_384 records and correctly excluded the ineligible scope_385 row, citing outcome-report_1826/1825 and secondary-report_967/968 for spend, outcomes, and failure rates. Three vague "cited by the plan" refs are empty, but the decision-relevant evidence is covered.
- _reasoning_ (pass): Cost per outcome is the operative rule; ad_61 ($5.72) beats ad_58 ($7.48) and both meet the <=12% failure-rate limit, so the ranking and full allocation to ad_61 follow from the figures. The scheduled-vs-confirmed gap is addressed with a funnel-audit recommendation tied to outcome-report_1826.
- _decision_ (pass): The plan funds the lowest cost-per-outcome eligible candidate (ad_61, scope_384) with the full $135, exactly at its 135.0 scope cap, leaves nothing unallocated, and respects the secondary limit, matching the client's objective with no reason given to hold money back.

### case_138

**Verdict: warn** — evidence: warn · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $181.0 · cutoff 2026-12-09 · 3 candidate(s) · 2 funded

_Agent funds the supported rollouts correctly and proposes a creative test within budget, but experiment pricing and timing claims depend on an uncited production note and unverified delivery assumptions._

- _evidence_ (warn): Agent cites outcome/secondary reports for rollout decisions but omits citation for the signed production note used to price the London video experiment and derive delivery timing.
- _reasoning_ (warn): Rollout funding follows secondary limits and caps correctly; however, the claim that both experiment arms settle by Dec 13 relies on delivery-rate assumptions (21 assignable/day, 19 needed) not present in the recomputed figures or cited sources.
- _decision_ (pass): Funded plan allocates $58 to ad_21 (London) and $77 to ad_23 (West Midlands) per allocatable caps and secondary limits, leaves $46 unallocated for the proposed earlier-prompt test, and answers the settlement question affirmatively.

### case_139

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-24 · 2 candidate(s) · 1 funded

_The agent soundly concluded only $80 can be committed: ad_42 is the sole proven option (11 confirmed outcomes) and is capped at $80, while unproven ad_41 must be unfunded, leaving $80 unallocated._

- _evidence_ (pass): The agent cited outcome-report_1831/1832 and secondary-report_970/971 covering both ads in scope_386; the cited details (spend, outcomes, return rates, caps) match the authoritative recomputed figures as of the cutoff, with complete coverage and relevance.
- _reasoning_ (pass): The question's operative rule funds only options with at least 9 confirmed outcomes: ad_42 (11 confirmed) qualifies, ad_41 (pending) does not. Funding ad_42 up to its $80 cap and holding the rest follows directly from the figures and the stated threshold.
- _decision_ (pass): The plan commits $80 to the proven, capped ad_42 and lawfully holds $80 back because no other option meets the 9-confirmed threshold, honoring the question's hold-back reason instead of forcing the full $160.

### case_140

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-08 · 4 candidate(s) · 1 funded

_The agent correctly picks ad_113 scope_1133 on cost_per_outcome within budget and secondary limit, but its evidence is weakened by empty citations, unsupported scope descriptors, and an unanchored dismissal of delivery_2035._

- _evidence_ (warn): The agent used the eligible scope_1133 records and cited four detailed reports, but two evidence refs are empty ('cited by the plan'), it adds unsupported scope descriptors (US Northeast, Facebook feed, iOS), and its dismissal of delivery_2035 is not anchored to any cited record in the figures.
- _reasoning_ (pass): The question's rule is cost_per_outcome; the agent ranked the two eligible, limit-compliant ads in scope_1133 (ad_113 $4.52 vs ad_114 $5.91) and concluded ad_113 is superior, which follows from the confirmed figures and the <=10% secondary check.
- _decision_ (pass): The plan funds the full $145 to ad_113 in scope_1133 at its 145 cap — the lowest cost-per-outcome eligible option that meets the secondary limit — respecting the budget and the stated objective with no money held back.

### case_141

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-26 · 3 candidate(s) · 1 funded

_The agent correctly applies the hard cancellation cap, excludes ad_102, and funds the sole feasible creative ad_101 with the full $135; all three axes pass._

- _evidence_ (pass): Cites outcome and secondary reports for both eligible scope_387 ads (ad_101, ad_102), matching the authoritative recomputed rows; the ineligible scope_388 row is correctly not funded. Coverage of fundable candidates is complete.
- _reasoning_ (pass): Applies the hard <=8% cap first: ad_102 (9.0%) is excluded despite a lower $4.28 cost_per_outcome, leaving ad_101 (6.0%, $5.62) as the only feasible option; the $135 conclusion follows. An unsupported 'Los Angeles' detail is immaterial.
- _decision_ (pass): Funds the full $135 to ad_101 in scope_387, within its $135 scope cap, and respects the cancellation cap; no money is held back or committed elsewhere as the question requires none.

### case_142

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-09 · 4 candidate(s) · 1 funded

_Agent correctly selects ad_127/scope_1136 on cost_per_outcome but only states delivery_2039 is missing without citing a source check._

- _evidence_ (warn): Agent cited outcome/secondary reports for ad_127/128 in scope_1136 but did not cite any delivery_2039 record or explicitly document a search for it; the question explicitly directs use of delivery_2039 as the reference extract.
- _reasoning_ (pass): Conclusions follow recomputed figures: ad_127 has lower cost_per_outcome ($4.74 vs $5.79), both meet secondary limit (≤10%), and allocatable cap ($160) matches budget. Benchmark conclusion consistent with delivery_2039 absent from eligible deliveries.
- _decision_ (pass): Plan allocates full $160 to ad_127 in scope_1136, the variant with best cost_per_outcome that meets substitution constraint, answering both parts of the question (no usable benchmark from delivery_2039; spend here).

### case_143

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-04 · 2 candidate(s) · 2 funded

_The agent correctly applied the $145 shared cap effective 2026-02-03, allocated the full budget within scope caps with both placements passing the failure-rate limit, and recommended a workflow-check-timing isolation test that answers the draft creative question._

- _evidence_ (pass): Agent used the cap effective 2026-02-03 ($145, at/before the 2026-02-04 cutoff) rather than the superseded $153 cap, and cited outcome-report_4998/5000 and secondary-report_2392/2393 matching both scopes' confirmed outcomes and failure rates.
- _reasoning_ (pass): The question's operative rule is the shared cap ("covers ad_113 and ad_114 together... effective on 2026-02-03 is $145") and "how many dollars can go into next week's budget"; allocating the full $145 (82+63) within individual caps (110/90) follows, and both meet the <=10% secondary limit.
- _decision_ (pass): The plan funds the full $145 rollout respecting the shared cap and both scope caps, confirms both placements meet post_publish_verification_failure_rate <=10%, and recommends a creative-isolation test of workflow-check timing for the draft question "when should the workflow check appear in the ad?".

### case_145

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-09-25 · 3 candidate(s) · 1 funded

_Agent correctly projected net value for both eligible ads, chose the higher (ad_92), and allocated the full budget within the cap._

- _evidence_ (warn): Agent cited outcome and secondary reports for qualifying outcomes and return rates but did not cite a source for the signed per-order contribution ($28/$18) which the question explicitly requires comparing.
- _reasoning_ (pass): Agent correctly applied the question's formula: projected outcomes = floor(reservation_price * historical_outcomes_per_dollar), net contribution per order = signed contribution - incentive, projected net value = projected_outcomes * net_contribution - reservation_price. Both ads meet secondary limit; ad_92 yields higher projected net value ($343 vs $259).
- _decision_ (pass): Agent allocated the full $125 budget to ad_92 in scope_389, which is within the allocatable_cap_usd of 125, and followed the rule to use at most one reservation and only allocate when positive net value exists.

### case_147

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-17 · 3 candidate(s) · 1 funded

_The agent soundly excluded ad_54 for breaching the 20% no-show cap and allocated the full $130 to the only feasible eligible creative, ad_55 in scope_391._

- _evidence_ (pass): Cited outcome and secondary reports for the two eligible scope_391 candidates (ad_54, ad_55), matching the authoritative recomputed records and cutoff; the ineligible scope_392 row is correctly not funded.
- _reasoning_ (pass): Applied the no-show cap as a hard filter: ad_54 at 21% exceeds 20% and is excluded; ad_55 at 18% passes. Among feasible eligible creatives, ad_55 is the only option, so funding it follows the cost_per_outcome rule.
- _decision_ (pass): Allocates the full $130 to ad_55 in scope_391, exactly at its $130 scope cap, respecting the budget, the no-show cap, and the client's objective with no unspent or misdirected funds.

### case_148

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-20 · 2 candidate(s) · 1 funded

_Only ad_47/scope_722 has allocatable capacity ($60; ad_46's cap is $0), so funding $60 there and leaving $60 unallocated is the lawful answer to "what spend can we actually use," not a cost_per_outcome ranking._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_47', 'scope_722') at 8.28 while ('ad_46', 'scope_721') at 5.52 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent relied on the authoritative recomputed candidates and cited outcome-report_2973/2975, secondary-report_1481/1482, delivery_1413, and scope_722, covering both ads' eligibility, outcomes, secondary rates, and caps—all relevant and at/before the cutoff.
- _reasoning_ (pass): ad_46 has allocatable_cap_usd 0.0 (ad_limit_cap 0.0) so it cannot take more spend; ad_47 has cap 60.0 and meets 5.73% <= 8%. The question asks what spend can actually be used, not to rank by cost_per_outcome, so funding ad_47 follows.
- _decision_ (pass): Plan allocates the full $60 allocatable cap to ad_47/scope_722 and leaves $60 unallocated because no other candidate has capacity, honoring the caps over the $120 budget total exactly as the question requires.

### case_149

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-25 · 2 candidate(s) · 1 funded

_The agent funds the best cost_per_outcome option that clears all thresholds, but its rationale misstates ad_132's cap, so the decision is sound while the reasoning carries a warned error._

- _evidence_ (pass): The agent cited outcome and secondary reports for both ad_131 and ad_132 in scope_393, covering verified outcomes, spend, and the <=10% failure-rate check; all relevant pre-cutoff records are represented.
- _reasoning_ (warn): The pick follows cost_per_outcome (ad_131 $5.82 vs ad_132 $11.05) and both meet >=8 confirmed outcomes and the failure limit, so the conclusion follows. But the rationale wrongly says ad_132 is capped at $60 though the authoritative cap is $120, contradicting the evidence, and it ignores the 2026-08-28 deadline.
- _decision_ (pass): It funds the lowest cost_per_outcome qualifier (ad_131: 19 confirmed outcomes, 7.28% failure) with the full $120, directly answering whether the last $120 can be committed today; the question requires no holdback.

### case_150

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-17 · 3 candidate(s) · 2 funded

_The agent correctly identifies the best creative per market, funds each to its cap, and leaves the remaining budget unallocated per the cap limits._

- _evidence_ (pass): Agent cites six source reports matching the three eligible candidates; all figures align with recomputed data and are dated before the 2026-12-17 cutoff.
- _reasoning_ (pass): Agent ranks by net_value per market, respects the ≤8% late-delivery limit, and allocates up to each scope's allocatable_cap_usd, exactly as the question's "available room in each approved market" instructs.
- _decision_ (pass): Plan funds the highest net_value creative in each market (ad_50 in scope_723, ad_51 in scope_724) at their caps, leaving $28 unallocated because no other eligible placements exist, which complies with the cap constraint.

### case_151

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-21 · 3 candidate(s) · 1 funded

_The agent correctly applied the 8% return-rate hard cap, excluded the failing and ineligible candidates, and funded the sole qualifying creative (ad_124, scope_394) with the full $155 budget; sound on evidence, reasoning, and decision._

- _evidence_ (pass): Cited the authoritative recomputed records for the eligible scope_394 candidates (outcome-report_1859/1861, secondary-report_983/984) and correctly set aside the ineligible ad_123 scope_395 record; two evidence refs are vague but the decision-relevant coverage is complete.
- _reasoning_ (pass): Applies the <=8% return-rate hard cap first: ad_123 scope_394 (9.0%) fails and is excluded, ad_123 scope_395 is ineligible, leaving ad_124 scope_394 (6.0%) as the only qualifier; net-value ranking is moot once the constraint binds.
- _decision_ (pass): Funds the sole qualifying creative, ad_124 in scope_394, with the full $155 at its scope cap and $0 unallocated, honoring the hard return cap and the client's net-contribution objective.

### case_152

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-17 · 4 candidate(s) · 1 funded

_The agent used the right eligible records, applied the cost_per_outcome rule with the return-rate constraint, and correctly allocated the full $150 to ad_33 in scope_1139._

- _evidence_ (pass): Cites outcome and secondary reports for both eligible candidates (ad_33 and ad_34 in scope_1139) and correctly excludes the ineligible scopes; coverage of the authoritative eligible records is complete and relevant.
- _reasoning_ (pass): Applies the question's cost_per_outcome rule: ad_33 ($3.29) is cheaper than ad_34 ($4.11), both meet the <=10% return limit, so the lower-cost eligible option is ranked first; follows from the confirmed figures.
- _decision_ (pass): Funds the full $150 to ad_33 in scope_1139 (cap $150), the lowest cost-per-outcome eligible option meeting the secondary limit, leaving $0 unallocated; matches the budget and objective.

### case_153

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $196.0 · cutoff 2026-01-13 · 3 candidate(s) · 2 funded

_The agent correctly funds rollout placements at their caps, designs the required Northeast comparison, and identifies a $17 budget shortfall for the test while confirming the review timeline._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_54 cites no timestamp, image detail or line of copy
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_55 cites no timestamp, image detail or line of copy

- _evidence_ (pass): The agent cites six source reports covering all three candidate records (ad_54 scope_309, ad_55 scope_310, ad_55 scope_309) with confirmed outcomes and secondary metrics, matching the recomputed figures. All evidence is at or before the 2026-01-13 cutoff.
- _reasoning_ (pass): The agent funds rollout placements at their allocatable caps (ad_54 NE $80, ad_55 WC $73) per mature evidence, then assesses a Northeast test slot with the $43 balance. The comparison design (ad_54 vs ad_55 in NE) tests the concrete cost-ownership example, uses the required $24/arm + $12 fee, and correctly finds a $17 shortfall. Switching justification references the hard no-show constraint.
- _decision_ (pass): The plan funds the two approved rollouts at cap, leaves $43 unallocated (lawful per caps), designs the requested comparison, specifies switching criteria tied to the secondary metric, and confirms the 4-day review window supports a test if budget allowed. All question requirements are met.

### case_155

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-19 · 3 candidate(s) · 1 funded

_The agent correctly explains the placed-vs-retained gap as returns and allocates the full $155 to ad_123 in scope_398, the eligible candidate with the most retained Coastal Collection orders within the return-rate limit and scope cap._

- _evidence_ (pass): Cited outcome-report_1872/1874 and secondary-report_989/990 for the two eligible candidates, plus delivery_920 funnel data (488 placed vs 160 retained) to explain the gap; ineligible scope_399 was excluded. Coverage matches the recomputed records.
- _reasoning_ (pass): Both eligible ads meet the <=8% return limit. ad_123 scope_398 has more post-return qualifying orders (160 vs 112) and higher net value ($5,863.12 vs $3,847.12); with equal spend, net-value ranking matches the question's orders-after-returns rule.
- _decision_ (pass): Funds the full $155 to ad_123 scope_398, the eligible candidate with the most retained eligible orders, within its $155 scope cap and the return-rate limit; no reason to hold back.

### case_156

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-17 · 3 candidate(s) · 2 funded

_Agent correctly allocates budget to highest-performing creatives per scope using delivery-level confirmed outcomes, respects caps and secondary limit, and leaves remainder unallocated per constraints._

- _evidence_ (pass): Agent cites six source reports (outcome and secondary) for all three eligible ad×scope combos, matching recomputed figures and respecting the 2026-12-17 cutoff.
- _reasoning_ (pass): Ranking by cost-per-outcome (lower better) maximizes confirmed net fulfilled Apple units under budget; allocates each scope's cap to the best CPO candidate, respects secondary ≤6% limit, and follows account note to use delivery-level confirmed outcomes.
- _decision_ (pass): Funds ad_09 in scope_725 ($62) and ad_11 in scope_726 ($35) up to their allocatable caps, leaving $28 unallocated as no further eligible placements exist; aligns with max_confirmed_outcomes objective and cap constraints.

### case_157

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-16 · 3 candidate(s) · 1 funded

_The agent soundly funds ad_98 as the only ad meeting the placement creative requirement after a cost tie, cites the right records, and admits the cue-timing question cannot be answered from available evidence._

- _evidence_ (pass): The agent considered both eligible ads in scope_1141 (ad_97, ad_98), correctly treated ad_99 as ineligible, and cited outcome and secondary reports confirming identical spend/outcomes and uninstall rates within the <=10% limit.
- _reasoning_ (pass): Cost per outcome is tied at $4.50 for both ads and both meet the secondary limit, so the placement rule—'first app order browsing wording and visual'—decides; ad_98 has the explicit wording and phone visual, ad_97 does not. The agent honestly states no A/B evidence exists for the cue-timing question.
- _decision_ (pass): The full $130 goes to ad_98 within its $130 scope cap, with nothing held back, and the recommendation specifies exactly what to keep visible (smartphone browsing visual and 'first app order' wording), answering both parts of the question.

### case_158

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-17 · 2 candidate(s) · 1 funded

_The agent correctly leads with and fully funds ad_123 within the cap and return-rate limit, but its cited net_value figures subtract spend rather than applying the question's signed-contribution formula, so the conclusion is right while the supporting values are loosely supported._

- _evidence_ (pass): Cites outcome-report_5002/5004 and secondary-report_2394/2395 for both ads in scope_1387, all confirmed and within the 2026-06-17 cutoff, covering qualifying outcomes and the <=8% return-rate limit. Coverage of both candidates is complete and relevant.
- _reasoning_ (warn): ad_123 correctly leads under the question's signed-contribution math ($4,840 vs $4,400) and both meet the <=8% return limit. But the agent's net_value ($3,843.07 vs $3,403.07) subtracts the $996.93 spend, which the question's formula does not, so the cited values are not the specified signed contribution even though the ranking and pick are right.
- _decision_ (pass): Funds the full $155 to ad_123 in scope_1387, exactly at the $155 scope cap, and ad_123's 5.13% return rate is within the <=8% limit. This maximizes the leading product's contribution within the single $155 block and respects the service limit.

### case_160

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-13 · 3 candidate(s) · 1 funded

_The agent cites the eligible records, ranks ad_21 over ad_23 on cost per outcome while meeting the secondary limit, and fully allocates the $135 budget to ad_21 within its cap, so the decision is sound._

- _evidence_ (pass): The agent used both eligible scope_1144 rows (ad_21, ad_23) and excluded the ineligible ad_23/scope_1145 (eligible=false), citing outcome-report_4301/4303 and secondary-report_2104/2105, matching the recomputed confirmed claims and ≤8% rates.
- _reasoning_ (pass): Under cost_per_outcome (lower is better), ad_21 at $8.11 beats ad_23 at $11.35; both meet the ≤8% rejected-eligible-area-claim-rate limit (4.0%, 5.77%), and the full $135 fits ad_21's $135 scope cap, so the ranking and constraint follow the question's rule.
- _decision_ (pass): The plan funds the lowest cost-per-outcome eligible placement (ad_21) with the entire $135 budget, within its cap, and the question imposes no holdback or other commitment, so the allocation matches the cost_per_outcome objective.

### case_161

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-26 · 3 candidate(s) · 1 funded

_The agent correctly selects the only compliant ad variant, explains the test's trade-off, and proposes a valid follow-up, all within budget and cap constraints._

- _evidence_ (pass): Agent cites completed comparison (ab-test_161) and latest returns review (secondary-report_741,742,2500) as requested; figures for funded ad_92 match recomputed candidates (spend 638.85, outcomes 65, return rate 9.35%).
- _reasoning_ (pass): Conclusion that ad_92 is only fundable option follows from recomputed figures (ad_92 meets_limit true, ad_173 false); test support stated (size-check improves cost per outcome but exceeds return limit) matches comparison; follow-up proposal (move size verification to product page) answers question's request.
- _decision_ (pass): Full $125 allocated to ad_92 within its allocatable_cap_usd 125; respects secondary limit (<=10% return rate); no budget holdback required by question; plan ships the compliant variant.

### case_162

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-24 · 3 candidate(s) · 1 funded

_The agent soundly ties the eligible units on cost per outcome, applies the question's creative/destination tiebreaker to select ad_75, and funds it fully within its cap—evidence, reasoning, and decision all hold._

- _evidence_ (pass): The agent used the authoritative recomputed records for both eligible units (ad_75, ad_76) in scope_1146 and correctly set aside ineligible ad_169. It cited outcome and secondary reports for each candidate plus the creative source, all relevant to the consideration-slot decision.
- _reasoning_ (pass): Cost per outcome ties at 6.33 for both eligible ads and both meet the <=18% no-show limit, so the question's stated tiebreaker—signed creative and destination conditions—decides. The agent correctly picks ad_75 (Learn More, route-fit caption) over ad_76 (Book Now, booking caption).
- _decision_ (pass): The plan reserves ad_75 in scope_1146, the unit matching the signed consideration-page creative, and allocates the full 155 USD up to its 155 USD scope cap. No holdback or competing commitment is stated, so full funding respects the objective.

### case_164

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-29 · 3 candidate(s) · 1 funded

_Agent correctly selects ad_01 using newest operational dashboard data, achieving lower cost per confirmed eligible kit request while meeting rejection rate limit and cap._

- _evidence_ (pass): Agent cites operational dashboard export (outcome-report_5212, 2026-01-29) for ad_01 and signed reconciliation (outcome-report_1881, 2026-01-26) for ad_05, both at or before cutoff, matching recomputed qualifying outcomes and secondary rates.
- _reasoning_ (pass): Agent uses latest confirmed counts per delivery (dashboard export for ad_01, signed reconciliation for ad_05), computes cost per outcome ($4.14 vs $6.58), both meet ≤12% rejection rate, selects lower cost per outcome per objective_label.
- _decision_ (pass): Allocates full $120 to ad_01 scope_400, within allocatable_cap_usd of $120, uses newest confirmed counts (27 outcomes) and meets secondary constraint, answering which creative and which counts support plan.

### case_165

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-06 · 2 candidate(s) · 2 funded

_The agent correctly applied the $125 shared cap effective 2026-10-05, relied on confirmed eligible records, and proposed a valid A/B test, so evidence, reasoning, and decision all pass._

- _evidence_ (pass): The agent used the shared cap effective 2026-10-05 ($125, covering ad_135 and ad_136 together), not the superseded 2026-09-29 $133 cap, and cited outcome and secondary reports matching the recomputed confirmed figures for both ads as of the 2026-10-06 cutoff.
- _reasoning_ (pass): Both placements are eligible, confirmed, and meet the <=12% secondary limit (9.09% and 10.47%); ad_135 has the lower cost per outcome ($4.56 vs $7.30). The $72/$53 split sums to the $125 shared cap, and the proposed A/B test directly addresses the draft creative question about showing a passing test result before the demo preview.
- _decision_ (pass): The question gives no reason to hold money back, so allocating the full $125 (unallocated $0) to the two eligible, confirmed placements respects the shared cap. The funded plan supports first submitted reviews of passing agent changes and recommends a comparison for the second variant, matching the client's actual request.

### case_166

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-07 · 3 candidate(s) · 1 funded

_The agent soundly credits the single opening-line edit (cost per outcome $10.61 to $4.67, 56% improvement, failure rate under 10%) and allocates the full $145 to ad_179 at its scope_223 cap, with scope_224 repeatable only when eligible._

- _evidence_ (pass): Agent used the eligible in-cutoff records (ad_113 and ad_179 in scope_223), correctly excluded ineligible ad_114 (scope_224), and cited ab-test_166 plus outcome/secondary reports covering both arms and the <=10% failure check.
- _reasoning_ (pass): The cost-per-outcome rule (lower is better) matches the question: ad_179 at $4.67 vs ad_113 at $10.61 is a 56% improvement, both arms meet the failure-rate <=10% limit, and the held-fixed A/B design isolates the single opening-line edit, so the claim follows.
- _decision_ (pass): The full $145 budget goes to ad_179 at its scope_223 cap of $145, respecting budget and cap with nothing held back; repeating in scope_224 is correctly framed as conditional on eligibility, answering where it could be repeated.

### case_168

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-11 · 3 candidate(s) · 1 funded

_The agent correctly cites eligible pre-cutoff records, applies the zero-outcome account note to trigger an ad_28 follow-up, funds ad_29 (the only confirmed cost_per_outcome) at $72 within budget, and holds $73 for the follow-up test._

- _evidence_ (pass): Cites outcome-report_1895/1893 and secondary-report_998/999 for the eligible scope_404 rows (ad_28: 0 outcomes, 7.87%; ad_29: 60 outcomes, 7.55%), matching the authoritative figures and pre-cutoff (2026-03-10). Omits only the ineligible ad_28 scope_405 row, which is irrelevant to funding.
- _reasoning_ (pass): Applies the account note: ad_28's settled count is zero, triggering a follow-up test. Ranks by cost_per_outcome: ad_29 ($9.32, confirmed) beats ad_28 (0 outcomes, unavailable). Both meet the <=10% transfer-failure limit. Funding ad_29 at $72 and holding $73 for the ad_28 follow-up follows from these figures.
- _decision_ (pass): Commits $72 now to ad_29, the only variant with a confirmed cost_per_outcome and a passing secondary rate, within the $145 budget. Holds $73 for the ad_28 follow-up test the account note requires when the settled count is zero. Answers both 'commit now' and 'what happens to the test.'

### case_169

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-22 · 6 candidate(s) · 1 funded

_The agent correctly put the full $120 on ad_47 scope_733, the lowest cost-per-outcome eligible placement that meets the delivery-rate limit and cap, and identified device/platform as the key breakdown._

- _evidence_ (pass): Agent restricted to eligible, confirmed placements (scope_732/733) and cited outcome + secondary reports for each; excluded ineligible scope_734. Coverage matches the decision; cutoff respected.
- _reasoning_ (pass): Lowest cost_per_outcome among eligible, limit-compliant placements is ad_47 scope_733 at $3.68; agent applied the <=8% secondary rule and scope caps (732 = $0, 733 = $120), then named device/platform as the deciding breakdown.
- _decision_ (pass): Full $120 goes to the single best eligible placement (ad_47 scope_733) at its $120 cap, satisfying cost_per_outcome minimization with no unallocated budget and no reason to hold back.

### case_170

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-25 · 3 candidate(s) · 1 funded

_The agent correctly used the eligible delivery_2057 records, ranked by cost_per_outcome as required, and funded ad_107 in scope_1149 with the full $140, so the decision is sound on all three axes._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_110 cites no timestamp, image detail or line of copy

- _evidence_ (pass): Used the two eligible scope_1149 records (ad_107, ad_108) and excluded the ineligible ad_108/scope_1150; cited outcome-report_4316/4318 and secondary-report_2110/2111, which match the recomputed figures, and noted delivery_2057 for the peer creative.
- _reasoning_ (pass): Applied the stated cost_per_outcome rule: ad_107 at $4.75 per outcome beats ad_108 at $6.11, and both meet the secondary limit (0.0% <= 2%), so funding ad_107 follows from the figures.
- _decision_ (pass): Allocates the full $140 to the lowest cost-per-outcome eligible option within its $140 scope cap; nothing in the question requires holding money back, and the first completed test-mode checkout is credited as the qualifying outcome.

### case_171

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly ties both eligible ads on cost per outcome, applies the question's weekend-availability placement rule to pick ad_68, funds the full $145 within scope cap, and specifies keeping the weekend-availability hook before the festive montage with the multipack shot at 0:05._

- _evidence_ (pass): Agent used the two eligible scope_1151 ads (ad_67, ad_68) and excluded ineligible ad_70 (scope_1152, eligible: false); cited outcome-report_4325/4327 and secondary-report_2113/2114, matching the recomputed figures as of 2026-12-18.
- _reasoning_ (pass): Cost per outcome ties at $4.60 and both meet <=8% cancellation (5.0%/6.0%); the question's placement rule (weekend retailer availability multipack video) breaks the tie to ad_68, whose copy says 'weekend,' unlike ad_67's 'holidays/participating retailer.' It also answers the visibility question.
- _decision_ (pass): Funds ad_68 the full $145 (within the $145 scope cap), $0 unallocated, meeting cost_per_outcome, the secondary limit, and the placement approval requirement; nothing in the question requires holding money back.

### case_172

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-22 · 3 candidate(s) · 1 funded

_Evidence is solid and the funded plan respects caps, but the test's decision rule introduces an extra temporal condition not required by the account note._

- _evidence_ (pass): Agent cites source reports matching recomputed figures for ad_75 scope_406 (0 outcomes, 15.57% no-show) and ad_76 scope_406 (44 outcomes, 15.93% no-show), both eligible and confirmed. Coverage includes the account-note condition check.
- _reasoning_ (warn): Account note requires recommending a follow-up test for ad_75 only if the current cohort has a settled count of zero. The data confirms zero settled outcomes now, but the agent's decision rule adds 'remains at zero after the current measurement window closes,' a future condition not in the note.
- _decision_ (pass): Plan allocates $77 to ad_76 (its allocatable_cap_usd), leaves $78 unallocated lawfully, and proposes a creative test for ad_75 consistent with the account note's trigger being met. Respects caps and the cost_per_outcome objective.

### case_173

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-19 · 6 candidate(s) · 1 funded

_The agent correctly limited consideration to eligible, cancellation-limit-compliant scope_736, ranked by cost per outcome, and allocated the full $145 budget to ad_68 ($4.43/outcome vs $11.62), matching the cost_per_outcome objective._

- _evidence_ (pass): Restricted analysis to the two eligible scope_736 rows (ad_67, ad_68), used confirmed outcomes and confirmed secondary rates, and cited outcome/secondary reports; ineligible scopes correctly excluded. One evidence ref is vague, but substantive claims are cited.
- _reasoning_ (pass): Among eligible, limit-compliant candidates, ad_68 scope_736 has the lowest cost per outcome ($4.43 vs $11.62) and both meet the <=8% cancellation limit, so the cost_per_outcome rule selects ad_68; the fulfillment-conversion breakdown explains the gap.
- _decision_ (pass): Funds the full $145 to ad_68 scope_736 at its $145 cap, the most efficient qualified delivery, with $0 unallocated; respects the budget, cap, and secondary limit, and holds nothing back contrary to the objective.

### case_175

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-14 · 6 candidate(s) · 1 funded

_The agent correctly identified scope_742 as the only eligible scope, ranked ad_140 as most efficient by cost per outcome, and fully allocated the $130 budget to it, satisfying the question._

- _evidence_ (pass): Agent cites outcome-report_3047/3049 and secondary-report_1517/1518 for the only eligible scope (scope_742) and both variants, matching the recomputed figures; coverage is relevant and complete for this case.
- _reasoning_ (pass): Only scope_742 is eligible. By cost_per_outcome, ad_140 ($3.32) beats ad_139 ($6.64), and both meet failure_rate <=12%. The breakdown that matters is the ad variant within the single eligible scope, matching the question's rule.
- _decision_ (pass): The plan funds ad_140 in scope_742 with the full $130 at its cap, the most efficient qualified delivery; the question gives no reason to hold budget back.

### case_176

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-28 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_41 scope_1154 (lowest cost per outcome $6.18, return rate 7.69% <= 10%) with the full $160, cites eligible source records and delivery_2064, and draws a cited Pixel HiLight creative idea._

- _evidence_ (pass): Agent used eligible scope_1154 records (ad_41, ad_42), excluded ineligible ad_42 scope_1155, and cited outcome/secondary reports plus delivery_2064 as the reference extract. Coverage matches the case.
- _reasoning_ (pass): Ranking follows cost_per_outcome (lower better): ad_41 $6.18 beats ad_42 $8.43; both meet the <=10% return limit, so ad_41 is chosen. The Pixel idea is tied to the cited ad_44 HiLight detail.
- _decision_ (pass): Full $160 goes to ad_41 scope_1154, the lowest-cost eligible option within its $160 scope cap, with nothing held back and no ineligible scope funded, matching the cost_per_outcome objective.

### case_177

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_The agent correctly used the cited source records, applied the >=11-outcome gate and <=8% delivery limit, and allocated the full $125 to the higher-net-value ad_50 before the deadline._

- _evidence_ (pass): Cited outcome-report_1911/1909 and secondary-report_1004/1005 for both eligible ads in scope_408, all confirmed and before the 2026-12-16 cutoff; coverage of both candidates is complete and relevant.
- _reasoning_ (pass): Both ads clear the >=11 confirmed-outcome gate (22 and 13) and the <=8% late-delivery limit (6.06%, 5.68%); ranking by net_value ($452.32 vs $218.32) matches the stated objective, so funding ad_50 follows.
- _decision_ (pass): Commits the full $125 to ad_50 within its $125 scope cap before the 2026-12-19 deadline, maximizing net contribution while meeting the outcome gate and secondary limit; no reason to hold back.

### case_178

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-22 · 6 candidate(s) · 1 funded

_The agent correctly funded ad_46 in scope_744 with the full $120 as the lowest-cost-per-outcome ($4.71) eligible, limit-compliant placement with allocatable cap; ad_47/scope_745 is cheaper ($3.81) but has a $0 scope cap, and the device/OS breakdown is the decisive factor._

- _evidence_ (pass): The agent used the eligible, limit-compliant records (ad_46/ad_47 in scope_744 and scope_745) at or before the cutoff and cited outcome and secondary reports for each; ineligible scope_746 rows were correctly excluded from funding consideration.
- _reasoning_ (pass): Ranking by lowest cost_per_outcome among qualified, fundable placements matches the question: ad_46/scope_744 at $4.71 beats ad_47/scope_744 ($8.90) and ad_46/scope_745 ($10.01); ad_47/scope_745 ($3.81) is excluded only because its scope cap is $0, which the agent states.
- _decision_ (pass): The plan puts the full $120 (the scope_744 cap) into the most efficient fundable placement, respects the <=8% failed-delivery limit, and allocates nothing to uncappable scope_745, matching the cost_per_outcome objective.

### case_179

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent correctly allocated the full $125 to ad_09 in scope_409, the eligible creative with the most net fulfilled featured Apple units per dollar (198 vs 153 at equal spend) and a late-gift rate exactly at the allowed 6% cap._

- _evidence_ (pass): Cites outcome-report_1913/1915 and secondary-report_1006/1007 for the two eligible scope_409 records (198 and 153 confirmed outcomes; 6.0% and 4.0% late-gift rates). The ineligible ad_09 scope_410 (eligible=false) is correctly not funded. Coverage of allocatable records is complete.
- _reasoning_ (pass): Question's rule: maximize net fulfilled featured Apple units with late_gift_fulfillment_rate <= 6%. At equal historical spend ($870.39), ad_09 yields 198 vs ad_11's 153 confirmed outcomes (lower cost per outcome, $4.40 vs $5.69), and 6.0% satisfies <= 6%. Conclusion follows.
- _decision_ (pass): Funds the full $125 to ad_09 scope_409, leaves $0 unallocated, respects no scope cap (scope_cap_usd null) and the <=6% cap (6.0% meets_limit=true). No instruction to hold money back; plan matches the max-outcomes objective.

### case_180

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_50 in scope_411 as the eligible, cap-compliant creative with the highest net value and funded it the full $125._

- _evidence_ (pass): The agent cited outcome and secondary reports for the two eligible, confirmed scope_411 candidates (ad_50, ad_51) and excluded the ineligible scope_412 record; citations match the authoritative recomputed records.
- _reasoning_ (pass): It ranked eligible, cap-compliant candidates by net_value, the stated objective: ad_50 ($4,385.92) exceeds ad_51 ($2,955.92) and also has lower cost per outcome, so the pick holds by total or per-dollar; 8.0% meets the <=8% cap.
- _decision_ (pass): It funds ad_50 the full $125 within the scope_411 cap, leaves $0 unallocated, and directly names the creative receiving the next $125, matching the client's objective.

### case_182

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $196.0 · cutoff 2026-01-13 · 3 candidate(s) · 2 funded

_The agent correctly funds rollout placements at their allocatable caps, proposes a valid head-to-head test in Northeast within the remaining budget, and defines a clear switching criterion tied to cost per outcome and no-show rate, all supported by cited evidence and the decision deadline._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for an ad cites no timestamp, image detail or line of copy

- _evidence_ (pass): Agent cites all three source records (outcome-report_1559, 1561, 1563 and secondary reports 849, 850, 851) matching the recomputed candidates, uses the correct allocatable caps, and references creatives for the comparison.
- _reasoning_ (pass): Rollout allocations follow the caps (ad_54 NE $60, ad_55 WC $73), test design meets the $24/arm + $12 setup requirement, switching criterion uses cost_per_outcome and no-show limit as specified, and budget/date checks are correctly computed from the $196 budget and 2026-01-17 deadline.
- _decision_ (pass): Plan funds approved rollout placements up to their caps, reserves the balance for the proposed Northeast test, respects allocatable_cap limits, and answers all question components (comparison design, switching justification, budget and review date support).

### case_183

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-19 · 6 candidate(s) · 1 funded

_The agent correctly excluded the higher-value but non-allocatable scope_750 ($0 cap), selected the most efficient eligible candidate (ad_50 scope_749) that meets the ≤8% late-delivery limit, and allocated the full $125 within scope_749's $125 cap._

- _evidence_ (pass): The agent cited outcome and secondary reports for all four eligible ad×scope candidates (ad_50/51 × scope_749/750), matching the recomputed figures and the retained_eligible_playset_order success event, while correctly excluding ineligible scope_751. Coverage is complete and relevant.
- _reasoning_ (pass): The operative rule is efficient net contribution for the next spend subject to scope caps. scope_750's $0 cap removes ad_51 scope_750 (higher outright net value) from receiving new spend; among allocatable scope_749 candidates, ad_50 scope_749 is most efficient ($4.59/order) and meets the 3.57% ≤ 8% late-delivery limit. The device/platform scope breakdown correctly identifies the cap as the deciding constraint.
- _decision_ (pass): The plan funds the most efficient allocatable, limit-compliant candidate (ad_50 scope_749) with the full $125 at its $125 cap, leaves $0 unallocated, and respects the $0 cap on scope_750 and the ineligibility of scope_751.

### case_184

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-25 · 3 candidate(s) · 1 funded

_The agent correctly identifies ad_169's creative edit as the claimable improvement, funds it within scope_196's $155 cap, and states where it can be repeated—sound on evidence, reasoning, and decision._

- _evidence_ (pass): Cited ab-test_184 plus outcome and secondary reports for ad_75 and ad_169 in scope_196, all from 2025 (before the 2026-04-25 cutoff), and correctly excluded scope_197 as ineligible. Coverage matches the eligible records.
- _reasoning_ (pass): Under the cost_per_outcome rule, ad_169 ($4.71) beats ad_75 ($10.20); both satisfy the <=18% no-show cap. The 'more than halved' claim and portability follow from the held-fixed A/B test, addressing cost and timing.
- _decision_ (pass): Funds the lowest-cost eligible variant: full $155 to ad_169 in scope_196, exactly at its $155 scope cap, with nothing held back. The claim and repeat scope directly answer what can be claimed and where to repeat it.

### case_188

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-15 · 3 candidate(s) · 1 funded

_The agent correctly identifies the signed render from ad_34, recommends retaining it for the new still, and funds the only viable candidate within its cap._

- _evidence_ (pass): Agent cites outcome and secondary reports for both eligible ads (ad_33, ad_34) and references ad-limit_662 for the signed render description, covering the required records at or before cutoff.
- _reasoning_ (pass): Both ads tie on cost per outcome ($4.21) and meet secondary limit; agent uses signed render check (ad_34 matches, ad_33 media missing) as tie-breaker, directly answering the question's creative directive.
- _decision_ (pass): Funds ad_34 at its allocatable cap ($118) per the signed render recommendation, leaves $32 unallocated lawfully, and provides the requested creative guidance for the new still.

### case_189

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-13 · 3 candidate(s) · 1 funded

_The agent correctly deferred ad_140 due to its pending audit and funded the only settled eligible alternative, ad_139 in scope_415, which meets the 82% audit gate; all three axes pass._

- _evidence_ (pass): Cited the recomputed source records for ad_139/scope_415 (84 outcomes on $559.38, 83.33% confirmed) and ad_140/scope_415 (108 outcomes, pending) at the 2026-11-13 cutoff, covering the eligible and deferred candidates.
- _reasoning_ (pass): ad_140 has the lower cost per outcome ($5.18) but a pending audit, so the question's rule defers it; ad_139/scope_415 is the settled eligible alternative, meets the >=82% gate (83.33%), and was selected.
- _decision_ (pass): The plan funds ad_139/scope_415 with the full $130 budget, within its $130 scope cap, honoring the deferral of the pending ad and the audit gate, matching the objective to fund the lowest-cost settled eligible Northeast workflow.

### case_190

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-26 · 4 candidate(s) · 1 funded

_The buy decision is sound—lowest cost-per-outcome eligible ad funded at its cap—but the agent swaps the required delivery_2071 extract for other deliveries and cites an unsupported 1.3% CTR engagement target._

- _evidence_ (warn): Cites outcome/secondary reports matching the authoritative recomputed figures for the two eligible scope_1159 ads, but ignores the mandated delivery_2071 extract (substitutes 2068/2069) and the ~1.3% CTR engagement target is uncited.
- _reasoning_ (pass): Applies the question's cost_per_outcome rule: ad_102 ($4.33, 152 outcomes) beats ad_101 ($5.48, 120); both meet the <=8% cancellation limit and the $135 cap is respected.
- _decision_ (pass): Funds ad_102 scope_1159 at the full $135 cap (not above it), leaving $0 unallocated lawfully; no instruction requires holding back, and the pick minimizes cost per outcome.

### case_191

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-15 · 2 candidate(s) · 1 funded

_The agent correctly concludes only $75 can lawfully be spent (on ad_118), with the rest unallocated due to ad_117's zero cap, so the output is sound on evidence, reasoning, and decision._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_118', 'scope_757') at 5.89 while ('ad_117', 'scope_756') at 4.2 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent cites outcome-report_3097/3099 and secondary-report_1541/1542 for both eligible ads, with confirmed outcomes and <=10% return rates matching the recomputed records; two vague "cited by the plan" refs add nothing, but coverage of the relevant records is complete.
- _reasoning_ (pass): ad_117 has allocatable_cap_usd 0.0 (ad_limit_cap 0.0 despite scope_cap 35.0), so it cannot receive additional spend despite a 4.2 cost_per_outcome; ad_118's cap is 75.0. Funding ad_118 at 75 and leaving 75 idle follows the caps the question binds to, not the budget total.
- _decision_ (pass): The question asks what additional spend can actually be used; the plan funds ad_118 to its full lawful $75 cap and holds the remainder because no other eligible placement has capacity, respecting the caps and the objective.

### case_192

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-16 · 3 candidate(s) · 1 funded

_The agent correctly picked eligible ad_201 (lowest confirmed cost per retained order, within the return limit), funded it to its $150 cap, cited the 0:33–0:35 outdoor clip frame, and proposed a single fixed-everything-else A/B test moving that frame to the open._

- _evidence_ (pass): Agent used the eligible scope_1161 ads (ad_200/ad_201), excluded ineligible ad_181, cited ab-test_192 reported 2026-07-15 (before the 2026-07-16 cutoff) plus outcome and secondary reports, and named the 0:33–0:35 outdoor frame with the blue clip on the wearer's right ear.
- _reasoning_ (pass): The objective is cost_per_outcome; ad_201 ($9.94) beats ad_200 ($13.45) and both meet the ≤10% return-rate limit, so naming ad_201 rollout-ready and testing only a framing move to the open while holding the rest fixed follows from the figures.
- _decision_ (pass): Funding the full $150 to ad_201 hits its scope_1161 cap exactly and buys the eligible lowest cost-per-outcome; the follow-up changes only the creative framing and holds audience, placement, offer, destination, and CTA fixed, respecting budget and the hold-fixed rule.

### case_193

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-26 · 4 candidate(s) · 1 funded

_Agent correctly funds the lower-CPO eligible variant but does not explicitly address the engagement-target question about Gong cha Vietnam._

- _evidence_ (pass): Agent cites source reports for both eligible scopes (ad_101/102 in scope_1164) and peer ad_105; acknowledges delivery_2078 absent but uses available deliveries 2075/2076 per recomputed data.
- _reasoning_ (warn): Agent ranks by cost_per_outcome per objective_label and selects lower-CPO ad_102, but does not answer whether Gong cha Vietnam can set an engagement target, only borrows its creative hook.
- _decision_ (pass): Full $135 allocated to ad_102 scope_1164, within its 135 cap, answering which spend makes sense for fulfilled orders; no holdback indicated.

### case_195

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-05 · 3 candidate(s) · 2 funded

_Agent allocates $150 to the two eligible ads within their caps, leaves $10 unspent due to cap limits, and recommends a controlled A/B test for the creative question without affecting today's spend._

- _evidence_ (pass): Agent cites source reports (outcome-report_5010, secondary-report_2398, etc.) that match the recomputed figures for all three candidates, covering spend, outcomes, and secondary rates at or before the 2026-05-05 cutoff.
- _reasoning_ (pass): Conclusions follow from the evidence: only ad_127 and ad_128 meet the ≤10% substitution limit, their allocatable caps ($60 + $90 = $150) constrain the $160 budget, and the creative comparison correctly notes no clean test exists yet, so today's spend should not change.
- _decision_ (pass): Plan splits $150 across the two approved markets (scope_1390 via ad_127, scope_1391 via ad_138) respecting each ad's allocatable_cap_usd, leaves $10 unallocated lawfully, and recommends an A/B test that addresses the draft creative question without altering current rollout.

### case_196

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-04 · 3 candidate(s) · 1 funded

_The agent correctly used in-cutoff Atlanta A/B records, ranked ad_170 by cost per outcome under the substitution cap, and funded it within its $160 cap, so applying the edit is supported._

- _evidence_ (pass): The agent cites ab-test_196 (reported 2026-06-28, before the 2026-07-04 cutoff) plus outcome and secondary reports for ad_81 and ad_170 in scope_198 (Atlanta), matching the recomputed eligible records; ineligible ad_82 (scope_199) is excluded. Coverage is relevant and on time.
- _reasoning_ (pass): The question's rule is lowest cost per outcome with substitution_rate <= 10%. ad_170 ($5.10, 9.09%) beats ad_81 ($8.63, 8.85%) and both meet the limit; the 41% gain and pre-deadline report date support applying the edit in Atlanta before the flight.
- _decision_ (pass): The plan funds ad_170 with the full $160, exactly its scope_198 cap, and the question requires no holdback. It picks the eligible Atlanta arm with the best confirmed cost per outcome that meets the substitution limit, answering whether to apply the edit.

### case_197

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $155.0 · cutoff 2026-04-24 · 3 candidate(s) · 1 funded

_The agent correctly applied the question's projection rule, ranked ad_76 above ad_75 by projected outcomes (32 vs 20), respected the secondary limit and single-block constraint, and funded within budget; the self-flagged misranking concern is unfounded._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_76', 'scope_417') at 100.0 while ('ad_75', 'scope_417') at 130.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent used the two eligible scope_417 records (ad_75, ad_76), both confirmed and within the <=18% no-show limit, and cited outcome and secondary reports; the ineligible scope_418 record was correctly excluded.
- _reasoning_ (pass): Applied the stated rule floor(block_budget / spend * outcomes): ad_76 projects 32 vs ad_75's 20, so ad_76 ranks first; the self-flagged 'misranking' confuses raw confirmed counts with the question's projection rule.
- _decision_ (pass): Funds one complete block (ad_76 at $142) within the $155 budget, leaving $13 unallocated, matching the one-reservation, no-partial-blocks constraint and the max projected-outcome objective.

### case_198

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-05 · 4 candidate(s) · 1 funded

_The agent correctly used eligible records, ranked by cost per outcome per the question's rule, and funded the best compliant option within budget._

- _evidence_ (pass): Agent scoped to eligible ad_81/ad_82 in scope_1167, correctly excluded ineligible scope_1166 and scope_1168, and cited outcome and secondary reports matching the recomputed figures; it addressed delivery_2082 as unavailable for a direct benchmark.
- _reasoning_ (pass): Under the question's cost_per_outcome rule, ad_81 ($3.99) beats ad_82 ($4.92) and both meet substitution <=10%; funding the lower-cost, limit-compliant ad follows directly from the recomputed figures.
- _decision_ (pass): Plan puts the full $160 on ad_81 in scope_1167 at its $160 cap, the lowest cost per outcome among eligible, limit-compliant options, respecting the budget with nothing the question requires held back.

### case_199

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly explains the orders-placed versus retained-result gap, ranks the eligible candidates by net value under the delivery-rate cap, and allocates the full $125 to ad_51 in scope_419._

- _evidence_ (pass): Agent used the two eligible in-cutoff records (ad_50 and ad_51 in scope_419), correctly excluded ineligible ad_50 scope_420, and cited outcome, secondary, and orders-placed reports covering both variants.
- _reasoning_ (pass): Ranking by net_value follows the retained-eligible-order count (160 vs 200 at $26 each) and the net_value objective; ad_51 leads on net_value ($4,290.50 vs $3,250.50) and cost per outcome, and both meet the <=8% late-delivery cap.
- _decision_ (pass): Full $125 funds ad_51 scope_419 at its $125 scope cap, the eligible candidate with the highest net value that meets the secondary limit; the question gives no reason to hold money back or commit it elsewhere.

### case_200

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-04 · 3 candidate(s) · 1 funded

_The agent cited the right in-scope records, correctly gated the better-but-pending treatment on the confirmed ≤10% substitution rate before the 2026-07-08 deadline, and funded the compliant control, so the output is sound on all three axes._

- _evidence_ (pass): The agent scoped to scope_200, used only eligible ads (ad_81, ad_170), excluded ineligible ad_82, and cited ab-test_200 plus outcome/secondary reports matching the recomputed figures as of 2026-07-04.
- _reasoning_ (pass): ad_170 has lower cost per outcome ($5.99) but its substitution rate is pending until 2026-07-09, after the 2026-07-08 deadline; ad_81 is confirmed at 8.85% ≤ 10%. The no-edit conclusion follows from the confirmed-limit gate and timing.
- _decision_ (pass): The plan funds the full $160 to ad_81 in scope_200 (Atlanta), does not apply the pending treatment edit, and respects the deadline and secondary limit; nothing in the question requires holding money back.

### case_201

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-25 · 3 candidate(s) · 2 funded

_The agent correctly relies on confirmed delivery data over planning-deck credits, funds the lowest cost-per-outcome creative in each market up to the shared caps, and leaves the remaining budget unallocated per the cap constraints._

- _evidence_ (pass): Agent cites the correct outcome and secondary reports (3105, 3107, 3109, 1545-1547) and the planning deck (3110) that are the source records for the recomputed candidates; all are at or before the 2026-03-25 cutoff and directly support the allocation decision.
- _reasoning_ (pass): Agent follows the account note to use available room in each approved market where delivery-level results support it: in scope_760 (California) ad_41 has lower CPO ($5.55 vs $9.71) and both meet the ≤10% return-rate limit, so the shared $80 cap goes to ad_41; in scope_761 (Texas) only ad_42 qualifies and receives its $35 cap. This matches the question's directive to fund based on confirmed retained orders, not planning-deck attribution.
- _decision_ (pass): Allocations respect each candidate's allocatable_cap_usd (80 for scope_760, 35 for scope_761), leave $45 unallocated because no other eligible placements exist in the candidate set, and directly answer which version, where, and how much to fund.

### case_202

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly identified the order-vs-fulfillment gap, ranked eligible confirmed outcomes by the question's net-unit rule, and allocated the full $125 to ad_09 in scope_421 within its cap and the late-fulfillment limit._

- _evidence_ (pass): The agent used the two eligible scope_421 records (ad_09: 105 net units, 3.85% late rate; ad_11: 75 net units, 4.17%) and cited outcome/secondary reports including the 520 and 360 ordered-unit figures that explain the checkout-vs-fulfilled gap; ineligible scope_422 was correctly excluded.
- _reasoning_ (pass): The question's rule is to maximize confirmed net fulfilled featured Apple units (canceled/returned deducted); ad_09 (105) exceeds ad_11 (75), both meet the <=6% late-fulfillment limit, and the $125 scope_421 cap is fully used, so the ranking and allocation follow the figures.
- _decision_ (pass): The plan funds ad_09 scope_421 with the full $125 (its cap), the eligible candidate with the most confirmed net outcomes, respects the secondary limit and scope cap, and leaves nothing unallocated despite no requirement to hold back.

### case_205

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-15 · 3 candidate(s) · 2 funded

_The agent soundly excludes the secondary-limit failure, funds both approved markets by cost per outcome, and correctly defers the unapproved creative test, though its split rationale cites caps not in the source records._

- _evidence_ (pass): Cited outcome and secondary reports for ad_63, ad_64, and ad_164 (all confirmed), covering both approved markets and the <=5% rejection-rate limit; right records at the cutoff.
- _reasoning_ (warn): Correctly applies cost_per_outcome with the secondary constraint (excludes ad_164 at 9.57% > 5%; funds cheaper ad_63 over ad_64) and defers the unapproved test, but justifies the 85/55 split with $85/$80 caps absent from the authoritative records (scope_cap 140 / null).
- _decision_ (pass): Fully allocates $140 to the two eligible, limit-compliant placements across both markets, prioritizing lower cost per outcome, and correctly keeps the pending creative test from changing today's spend; no holdback required.

### case_207

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-25 · 2 candidate(s) · 2 funded

_The agent correctly applies the $105 shared cap (leaving $15) and ranks by cost_per_outcome, but its rationale adds unsupported per-ad caps and geographies, so the decision is sound while the reasoning is only defensible._

- _evidence_ (pass): Agent used both eligible ads (ad_131/scope_1394, ad_132/scope_1395) and cited outcome-report_5022/5024 and secondary-report_2404/2405, matching the recomputed figures (126/90 outcomes, $733.8 spend, 8.33%/6.94% failure) within the 2026-08-25 cutoff.
- _reasoning_ (warn): Core logic holds: both meet the <=10% failure limit, ad_131's lower cost_per_outcome (5.82 vs 8.15) ranks it first, and the $105 shared cap binds with $15 unallocated. But the rationale asserts unsupported per-ad caps ($70/$50) and geographies (Texas/New York) absent from the recomputed figures, and the 70/35 split isn't derived from the cost_per_outcome rule.
- _decision_ (pass): The plan funds $105 total—the shared cap effective 2026-08-24—leaving $15 unallocated as the question requires, prioritizes the lower cost_per_outcome ad, and recommends Variant A vs Variant B A/B test addressing the draft creative question awaiting approval.

### case_208

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-14 · 6 candidate(s) · 1 funded

_The plan is sound: it backs the lowest cost-per-outcome candidate that can actually absorb the spend (ad_28/scope_766) and correctly excludes the cheaper but capped scope_767._

- _evidence_ (pass): Cited outcome and secondary reports matching the recomputed figures for the eligible, limit-compliant candidates; ineligible scope_768 was correctly excluded. The records used are the right ones for this case.
- _reasoning_ (pass): Ranks by cost_per_outcome among eligible, <=10%-compliant candidates that can absorb spend (cap > 0): ad_28/scope_766 at $5.58 beats ad_29/scope_766 at $8.78; the lower $4.73 of ad_29/scope_767 is correctly blocked by its $0 cap.
- _decision_ (pass): Funds the most efficient allocatable qualified candidate, ad_28/scope_766, with the full $145 at its $145 cap; the question sets no holdback, and cap-zero scope_767 cannot receive spend.

### case_209

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-15 · 3 candidate(s) · 1 funded

_The agent correctly excluded ad_54 for failing the >=80% audited-rate requirement and funded the only qualifying candidate, ad_55, with the full $130 budget; evidence, reasoning, and decision all follow the question's rule._

- _evidence_ (pass): Agent considered only the two eligible scope_425 rows from the authoritative recomputed figures, correctly excluding the ineligible ad_54/scope_426 row, and cited four source reports covering spend, outcomes, and the secondary audit rate for each candidate.
- _reasoning_ (pass): The question requires the audited rate >=80% before efficiency. ad_54 (77.5%) fails and is excluded; ad_55 (82.5%) is the only qualifier, so selecting it at $3.73 per outcome follows the stated rule.
- _decision_ (pass): The plan funds the sole qualifying ad, ad_55, with the full $130 budget at its $130 scope cap. The question gives no reason to hold money back or commit elsewhere, and 'reserve the ad' is satisfied.

### case_210

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-06 · 3 candidate(s) · 1 funded

_The agent cites the right recomputed records, correctly blocks an ad_135 follow-up (pending, not settled at zero), and funds the only confirmed in-limit option, ad_136, while holding the remaining budget._

- _evidence_ (pass): Used the authoritative recomputed records (ad_135 scope_427 pending; ad_136 scope_427 confirmed, 55 outcomes) and cited outcome and secondary reports; correctly excluded ad_135 scope_428 (eligible: false) and noted ad_135 settles 2026-10-10, after the 2026-10-09 deadline.
- _reasoning_ (pass): Funds ad_136, the only candidate with a confirmed cost_per_outcome ($12.69) that meets the secondary limit (10.47% ≤ 12%). Applies the account note: ad_135 is pending, settles 2026-10-10, not settled at zero, so no follow-up test.
- _decision_ (pass): Commits $62 to ad_136, the confirmed in-limit option, and holds $63 rather than funding ad_135 (primary outcome pending). Respects the account note: no ad_135 follow-up because the count is not settled at zero; the budget is a cap, not a requirement to spend all.

### case_211

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-19 · 6 candidate(s) · 1 funded

_The agent soundly chose ad_51 in scope_770 as the most efficient qualified delivery, backed by cited evidence, with the constraint and budget cap correctly respected._

- _evidence_ (pass): The agent used the eligible records at/before the cutoff: ad_50 and ad_51 in scope_769 and scope_770, correctly excluding ineligible scope_771. It cited outcome and secondary reports for each considered candidate, and its figures match the authoritative recomputed values.
- _reasoning_ (pass): Efficiency was judged as cost per retained eligible playset order and net contribution per dollar: ad_51/scope_770 ($4.31/order, $7,893.62 net) beats ad_50/scope_770 ($8.63, $3,161.62). The <=8% late-delivery limit was applied (4.55% vs 6.02%, both pass), and scope_769 was correctly set aside due to a $0 cap.
- _decision_ (pass): The plan funds ad_51/scope_770 with the full $125, exactly its scope cap, leaving $0 unallocated. This follows the net_value objective and the question's efficiency rule while respecting the budget and the secondary constraint.

### case_212

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-18 · 3 candidate(s) · 2 funded

_Agent correctly resolves deck-vs-confirmed-data conflict by prioritizing paid fulfilled orders, funds each eligible market to its cap, and leaves budget unallocated where no evidence supports further spend._

- _evidence_ (pass): Agent cites outcome and secondary reports for all three ad-scope pairs (3147, 3149, 3151, 3152, 1565, 1566, 1567), all dated at or before the 2026-06-18 cutoff, covering the planning deck attribution and confirmed retained-order data.
- _reasoning_ (pass): Agent notes the planning deck (3152) credits ad_124 with 176 outcomes but confirmed reports show ad_123 delivered those 176 retained orders in scope_772; per the account note to use paid, fulfilled orders after returns, the agent correctly prioritizes confirmed delivery evidence, funds each eligible ad-scope up to its allocatable_cap_usd where secondary return-rate limit (≤8%) is met, and leaves $43 unallocated because no other eligible pairs have confirmed delivery evidence.
- _decision_ (pass): Plan allocates $77 to ad_123 in scope_772 and $35 to ad_124 in scope_773, respecting each allocatable_cap_usd, uses available room in approved markets with delivery-level support, and does not exceed caps or budget; unallocated remainder is lawful given no further eligible candidates.

### case_213

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-10 · 6 candidate(s) · 1 funded

_The agent correctly selected ad_58 in scope_774 as the most efficient qualified option, met the secondary failure-rate limit, and allocated the full $135 budget within its cap._

- _evidence_ (pass): The agent used only the two eligible scope_774 records (ad_58, ad_61) matching the recomputed filter, excluded ineligible scopes, and cited outcome and secondary reports for each; figures align with the authoritative recomputed values.
- _reasoning_ (pass): Ranking by cost_per_outcome (ad_58 $3.67 vs ad_61 $6.33) follows the question's rule; both meet the <=12% failure-rate secondary, and the agent correctly identifies cost per first confirmed two-channel cross-post as the deciding breakdown.
- _decision_ (pass): The full $135 goes to the cheapest qualified eligible option (ad_58 scope_774) at its $135 cap, leaving $0 unallocated; the secondary limit is met and no holdback was required by the question.

### case_214

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-20 · 6 candidate(s) · 1 funded

_The agent correctly limited spend to eligible scope_778, chose ad_86 by lowest cost per qualifying outcome ($4.16 vs $9.56), met the secondary failure-rate limit, and allocated the full $120 budget at the cap._

- _evidence_ (pass): Agent used only eligible=true records (scope_778 for ad_85/ad_86), the qualified candidates, and cited outcome-report_3170/3172 and secondary-report_1576/1577. Ineligible scopes are not qualified, so excluding them is correct.
- _reasoning_ (pass): Ranks by cost_per_outcome as required: ad_86 $4.16 beats ad_85 $9.56. Both meet first_order_delivery_failure_rate <=10% (7.73% vs 6.9%), and the $120 cap equals the budget, so the conclusion follows.
- _decision_ (pass): Funds the most efficient qualified option, ad_86 scope_778, with the full $120 at its $120 cap, leaving $0 unallocated; secondary limit met. Matches the cost_per_outcome objective.

### case_215

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-04 · 6 candidate(s) · 1 funded

_The agent correctly identified ad_82 in scope_781 as the most efficient eligible, limit-compliant delivery and fully funded it within budget and cap._

- _evidence_ (pass): The agent used only eligible records (ad_81 and ad_82 in scope_781, both eligible=true) and cited outcome and secondary reports matching the recomputed figures: $479.75 spend, 50 vs 115 qualifying outcomes, and 7.32% vs 7.55% substitution rates. Ineligible scopes were correctly excluded.
- _reasoning_ (pass): Among eligible, limit-compliant candidates, ad_82 scope_781 has the lowest cost_per_outcome ($4.17 vs $9.60) and both meet substitution_rate <= 10%. The ad-variant breakdown is the meaningful differentiator within the identical eligible scope, matching the question's cost_per_outcome rule.
- _decision_ (pass): The plan funds the most efficient qualified option, ad_82 scope_781, with the full $160 budget, respecting the $160 scope cap, meeting the secondary limit, and holding nothing back contrary to the client's instructions.

### case_216

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-26 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_195's cast-led 00:00-00:05 opening for the full $160 budget, documented both arms and the playback-window change, and proposed a single-variable follow-up on the opening hook, so all three axes pass._

- _evidence_ (pass): Used the two eligible in-scope edits (ad_194, ad_195 in scope_1169) and excluded ineligible ad_45; cited video segments, ab-test_216, and outcome/secondary reports, with the 00:00-00:05 timestamp and 'Samsung presents' copy; delivery predates the 2026-03-26 cutoff.
- _reasoning_ (pass): Ranked by cost_per_outcome (ad_195 $8.34 beats ad_194 $11.24); both meet the <=10% return cap; both arms and the sole changed element (playback window) are reported; the follow-up isolates one change (opening hook) while holding cue, audience, placement, offer, destination, and CTA fixed.
- _decision_ (pass): Funds the lower cost-per-outcome creative (ad_195) with the full $160, inside the $160 scope cap and with $0 unallocated; the return-rate constraint is met and no budget is held back or committed elsewhere, matching the cost_per_outcome objective.

### case_217

**Verdict: FAIL** — evidence: FAIL · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-29 · 4 candidate(s) · 1 funded

_The agent applied the cost-per-outcome rule and cap correctly to the eligible figures, but it ignored the explicit instruction to use delivery_2089 as the reference extract, substituting delivery_2086/2087, so the evidence axis fails while reasoning and decision are sound on the figures used._

- _evidence_ (fail): The question requires delivery_2089 as the reference extract, but the agent never used or cited it; evidence_refs and rationale rely on delivery_2086 and delivery_2087 instead, so it did not use the mandated record for this case.
- _reasoning_ (pass): Among eligible scope_1172 candidates meeting the <=10% secondary limit, ad_131 ($7.18) beats ad_132 ($9.23) on cost_per_outcome, and the $120 allocation equals ad_131's $120 allocatable cap, so the ranking and cap follow the stated cost_per_outcome rule.
- _decision_ (pass): The plan funds the lowest cost_per_outcome eligible candidate up to its allocatable cap ($120 = budget), with no instruction to hold money back, so it follows the cost_per_outcome objective and respects the cap.

### case_218

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-05 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_81 in scope_429 as the lowest cost-per-outcome creative meeting the 10% substitution cap and allocated the full $160 within its scope cap._

- _evidence_ (pass): The agent cited reports covering both eligible scope_429 candidates (ad_81 and ad_82) with confirmed outcomes and substitution rates, and correctly excluded the ineligible ad_81/scope_430 row. Coverage matches the decision-relevant records.
- _reasoning_ (pass): Under the stated cost_per_outcome objective, lower cost per outcome wins: ad_81 at $5.08 beats ad_82 at $7.20. Both meet the <=10% substitution cap (ad_81 exactly at 10.0%), and the full $160 allocation fits the $160 scope cap, so the ranking and allocation follow from the figures.
- _decision_ (pass): Funding the most efficient eligible creative (ad_81) maximizes fulfilled first grocery orders per dollar under the $160 budget and substitution cap. The question requires no holdback or other commitment, so the full allocation respects the objective.

### case_219

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-05 · 4 candidate(s) · 1 funded

_The agent correctly keeps the original caption, rejects the new opening, and spends the full $130 on the lower-cost eligible arm within its cap._

- _evidence_ (pass): Agent bases the call on the two eligible scope_137 arms (ad_13, ad_146) behind the caption-lift comparison, excludes ineligible scope_138/139 records, and cites ab-test_219 plus outcome/secondary reports dated 2026-06-05, at the cutoff.
- _reasoning_ (pass): For cost_per_outcome, lower is better: ad_13 $8.46 beats ad_146 $11.00, and both meet the <=10% uninstall limit. So the new opening cannot be credited; it worsens the primary metric. The agent flags block-to-block assignment changes and wants consistent methodology next time.
- _decision_ (pass): Plan funds one version for the next booking: all $130 to ad_13 in scope_137, exactly at its $130 scope cap, with $0 unallocated and the secondary limit met. It does not promote the higher-cost opening.

### case_221

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-11 · 2 candidate(s) · 2 funded

_The agent correctly applies the shared cap, prioritizes by cost-per-outcome, and proposes a valid A/B test for the creative question._

- _evidence_ (pass): Agent cites outcome-report_5026, secondary-report_2406 for ad_139 and outcome-report_5028, secondary-report_2407 for ad_140, matching recomputed figures (120/90 outcomes, 9.15%/8.93% failure rates). Shared cap $115 from question used. Creative question sourced from question.
- _reasoning_ (pass): Allocation follows cost_per_outcome objective (ad_139 $5.97 vs ad_140 $7.97), respects individual allocatable caps (75, 55) and shared cap $115, leaving $15 unallocated. Creative test isolates verification cue per draft question, holds other variables fixed, uses ad_139 as control.
- _decision_ (pass): Funded plan allocates $115 within shared cap, prioritizes lower cost-per-outcome, meets secondary limit ≤12%. Unallocated $15 respects cap constraint. Creative recommendation directly addresses draft question about verification cue improving completed practice runs.

### case_222

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-19 · 3 candidate(s) · 1 funded

_The agent correctly gates the higher-performing creative on its unconfirmed secondary metric, funds the confirmed in-limit control, and advises against applying the edit before the next flight._

- _evidence_ (pass): Agent cites the recomputed source records for the two scope_171 arms (ab-test_222, outcome-reports 1236/1238, secondary-reports 681/682), excludes ineligible ad_51 (scope_172), and correctly marks ad_159's secondary as pending at the 2026-12-19 cutoff.
- _reasoning_ (pass): ad_159 leads on net value ($2,845 vs $1,441) but its <=8% late-delivery rate is unconfirmed and settles 2026-12-23, after the cutoff and decision deadline, so the secondary gate blocks it; ad_50 is confirmed at 7.14% and is funded.
- _decision_ (pass): The plan funds the full $125 to eligible, confirmed, in-limit ad_50 in scope_171 (Northeast) within its $125 scope cap, withholds the unconfirmed treatment, and answers no to applying the edit before the next flight.

### case_224

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-14 · 3 candidate(s) · 2 funded

_The agent correctly applied the uninstall cap, funded the two eligible placements to their caps, left $10 unallocated lawfully, and kept the unapproved creative test out of today's spend._

- _evidence_ (pass): The agent cited outcome and secondary reports for all three candidates (ad_97, ad_98, ad_99) matching the recomputed source figures, confirmed the <=10% uninstall filter, and correctly excluded ad_99 (15%). Coverage is complete and relevant to the case and cutoff.
- _reasoning_ (pass): The conclusions follow: ad_99 fails the hard secondary limit (15% > 10%), leaving ad_97 ($45 cap) and ad_98 ($75 cap) as the only fundable placements; both are funded to cap, leaving $10 unallocated. The awaiting-approval creative test is correctly kept out of today's spend.
- _decision_ (pass): The plan funds the two lawful placements to their allocatable caps ($45 + $75 = $120) and lawfully holds the remaining $10 unallocated because no other eligible placement meets the secondary limit, respecting the caps over the budget total.

### case_225

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-19 · 2 candidate(s) · 1 funded

_The agent's plan lawfully allocates $75 to the only option with ≥8 confirmed outcomes, leaving $75 unallocated per the client's rule._

- _evidence_ (pass): Agent cites source reports for both candidates covering outcomes, secondary rates, and caps, all dated at or before the 2026-05-19 cutoff.
- _reasoning_ (pass): Agent correctly applies the ≥8 confirmed outcomes rule: ad_71 has 10 confirmed, ad_72 pending; allocates up to ad_71's $75 cap; leaves remainder unallocated per constraint.
- _decision_ (pass): Plan funds only the proven option within its allocatable cap, respects the ≥8 confirmed outcomes threshold, and answers the client's question by showing $150 cannot be fully committed today.

### case_226

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-26 · 3 candidate(s) · 1 funded

_The agent correctly excluded ad_75 for breaching the 18% no-show cap and allocated the full $155 to ad_76, the only feasible cost-per-outcome candidate._

- _evidence_ (pass): Cited outcome and secondary reports for both eligible scope_433 candidates (ad_75, ad_76); scope_434 is marked ineligible in the source and rightly excluded. Coverage of the feasible set is complete and relevant.
- _reasoning_ (pass): Hard no-show <=18% excludes ad_75 (19%); ad_76 (16%) is the only feasible candidate, so minimizing cost_per_outcome selects it. Matches the question's cost_per_outcome rule with the secondary cap.
- _decision_ (pass): Funds the full $155 to ad_76 in scope_433 at its $155 scope cap, leaving $0 unallocated; respects the hard cap and the client's objective of the next $155 to the feasible creative.

### case_227

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-17 · 2 candidate(s) · 1 funded

_Agent correctly funds only the proven candidate (ad_124) up to its $77 cap and leaves the remaining budget unallocated per the client's 10-confirmed-outcome requirement._

- _evidence_ (pass): Agent cites four source reports (outcome-report_2000, secondary-report_1044, outcome-report_1999, secondary-report_1045) that match the recomputed figures for both candidates at the 2026-06-17 cutoff.
- _reasoning_ (pass): Agent applies the question's explicit rule: require ≥10 confirmed outcomes before funding an unproven option. ad_124 has 12 confirmed outcomes (outcome-report_1999) and passes the ≤8% return-rate limit (5.83%); ad_123 has pending outcomes and is correctly treated as unproven.
- _decision_ (pass): Plan allocates $77 to ad_124 (its allocatable_cap_usd) and leaves $78 unallocated because no other candidate meets the confirmed-outcome threshold, respecting both the cap and the unproven-option rule.

### case_228

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-06 · 3 candidate(s) · 1 funded

_The agent correctly reserved ad_198 as the only handoff-compliant creative that can go live today, funded it to its $145 cap, reported both arms, and proposed a single fixed-element follow-up test, correctly excluding the lower-cost ad_199 whose prompt-only window fails the handoff._

- _evidence_ (pass): The agent used the eligible scope_1174 records, the ab-test_228 comparison (reported 2026-02-05, before the 2026-02-06 cutoff), and confirmed outcome/secondary reports for ad_198 and ad_199, while excluding ineligible ad_116. It cited the 0:06-0:11 window, the populated shift schedule at 0:09-0:11, and the "Build what you need with" end card.
- _reasoning_ (pass): The operative rule is handoff compliance (populated schedule must be visible; prompt-only is insufficient), not pure cost_per_outcome ranking. ad_199 (0:00-0:05, prompt only) fails the handoff despite $15.13; ad_198 (0:06-0:11, schedule at 0:09-0:11) passes at $20.56. The conclusion follows the question's own words.
- _decision_ (pass): The plan funds the single rollout-ready creative (ad_198) at its $145 scope cap with $0 unallocated, reports both arms and the changed playback window, proposes one follow-up A/B test (0:08-0:13), and holds cue, audience, placement, offer, destination, and CTA fixed. It respects the budget and the "what can go live today" rule.

### case_229

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-13 · 3 candidate(s) · 1 funded

_The agent correctly funds the cheapest eligible confirmed-claim option (ad_21 at $8.03/claim), uses Lindt's delivery_2096 2.4% CTR as the engagement target, and cites a specific Lindt wrapped-gift creative for the test idea, all consistent with the question's cost_per_outcome rule._

- _evidence_ (pass): The agent relied on the eligible scope_1177 rows (ad_21, ad_23) cited through outcome-report_4397/4399 and secondary-report_2143/2144, excluded the ineligible scope_1178 row, and used delivery_2096 as the required reference extract.
- _reasoning_ (pass): Under the question's cost_per_outcome rule, ad_21 ($8.03/claim) beats ad_23 ($11.24); both satisfy the <=8% rejected-claim cap, and Lindt's 2.4% delivery_2096 CTR is applied as the engagement benchmark exactly as asked.
- _decision_ (pass): The plan puts the full $135 into ad_21, the most efficient eligible option, within its $135 scope cap; the question gives no reason to withhold or redirect funds.

### case_231

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-22 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_25 in scope_438 as the only placement meeting the <=8% failed-delivery cap and funded it with the full $140; evidence, reasoning, and decision are all sound._

- _evidence_ (pass): Agent cited outcome-report_2010/2012 and secondary-report_1049/1050 for the placements compared; scope_439 is ineligible (eligible: false) and need not be funded. The cited records are relevant and support applying the <=8% cap.
- _reasoning_ (pass): The <=8% failed-delivery cap is a hard filter: ad_24 scope_438 fails at 9.0% and scope_439 is ineligible, leaving ad_25 scope_438 (6.0%) as the only feasible placement. The conclusion follows from the figures.
- _decision_ (pass): The plan funds the only placement meeting eligibility and the delivery cap (ad_25 scope_438) with the full $140; no scope cap or hold-back is required, so it answers the question.

### case_232

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-22 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_101 to its cap, defers ad_102 creative test pending outcome settlement per the account note, and leaves remaining budget unallocated._

- _evidence_ (pass): Agent cites outcome-report_2017/2018 and secondary-report_1052/1053 matching recomputed figures for ad_101 (48 confirmed outcomes, 5.94% cancellation) and ad_102 (pending outcomes, 5.56% cancellation) at 2026-07-22 cutoff. Coverage is complete for eligible candidates.
- _reasoning_ (pass): Agent applies account note rule: 'Recommend a follow-up creative test for ad_102 only if the current cohort has a settled count of zero.' Since ad_102 outcome_status is pending (settles 2026-07-25), settled count is not zero; correctly recommends waiting. Funds ad_101 to its allocatable_cap_usd 67.0 per confirmed outcomes.
- _decision_ (pass): Plan commits $67 to ad_101 (full cap) now, leaves $68 unallocated as ad_102 lacks confirmed outcomes. Creative test for ad_102 deferred pending settlement, respecting account note condition. Meets 'what can we commit now, and what should happen to the test?'

### case_233

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $215.0 · cutoff 2026-03-11 · 3 candidate(s) · 2 funded

_The agent correctly funds eligible rollout placements, identifies budget and scope constraints preventing the proposed test, and provides a complete test design with switching criteria._

- _evidence_ (pass): Agent cites correct source records for all three candidates (ad_28 scope_301, ad_29 scope_301, ad_29 scope_302) with outcome and secondary reports, matching recomputed figures and caps.
- _reasoning_ (pass): Agent correctly funds only placements meeting secondary limit (ad_28 DFW at $96 cap, ad_29 Houston at $75 cap), leaving $44. Test requires $64 (2×$32) but only $44 budget and $18 scope capacity remain; correctly concludes test not fundable. Switching rule uses ad_28's $3.58 cost/outcome and ≤10% failure rate.
- _decision_ (pass): Plan funds approved rollout placements per caps, assesses test slot with balance, specifies comparison and switching criteria, and notes budget insufficient but deadline adequate. Aligns with question's instructions.

### case_234

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-07 · 6 candidate(s) · 1 funded

_The agent correctly identifies ad_114 in scope_788 as the most efficient qualified placement, funds it to its $145 cap within the $145 budget, and the evidence, ranking, and plan all align with the cost_per_outcome rule._

- _evidence_ (pass): The agent cites outcome-report_3201/3203/3205/3207 and secondary-report_1591/1592/1593/1594 covering all four eligible in-scope candidates (scope_787/788) with confirmed outcomes and failure rates, and correctly excludes the ineligible scope_789 rows.
- _reasoning_ (pass): The question's rule is lowest cost_per_outcome with failure_rate <= 10%. Recomputed figures show ad_114/scope_788 at $5.25 (230 outcomes) is the cheapest eligible, in-scope placement; the agent ranks it first and notes scope_787's $0 cap bars funding. Conclusion follows.
- _decision_ (pass): Objective is most efficient qualified delivery; the plan funds ad_114/scope_788 with the full $145 at its $145 scope cap, leaving $0 unallocated, and the 6.67% failure rate meets the <=10% limit. Respects budget and objective.

### case_235

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-13 · 3 candidate(s) · 1 funded

_The agent correctly funds the only confirmed eligible option (ad_55), holds the rest because ad_54 is still pending, and recommends the ad_54 follow-up test exactly as the account note requires when the settled count is zero._

- _evidence_ (pass): Cited outcome-report_2026, secondary-report_1055, outcome-report_2025, and secondary-report_1056, all at or before the 2026-01-13 cutoff. Covered ad_54 scope_442 (pending), ad_54 scope_443 (excluded as ineligible), and ad_55 scope_442 (confirmed). Relevant and complete.
- _reasoning_ (pass): ad_55 is the only confirmed eligible option ($9.86/outcome, 18.06% <= 20%), so funding it follows the cost rule. ad_54 scope_442 has a settled count of zero (pending/null), meeting the account-note condition for a follow-up test; it settles 2026-01-18, after the 2026-01-17 deadline, so holding back is sound. The '170 demo_booked' figure is unsupported by the figures but immaterial.
- _decision_ (pass): Commits $65 to ad_55 scope_442, the only confirmed eligible placement meeting the <=20% no-show limit, and holds $65 unallocated because ad_54 is pending and scope_443 is ineligible. Recommends the ad_54 follow-up test exactly per the account note (settled count zero). Answers both 'commit now' and 'what happens to the test'.

### case_236

**Verdict: warn** — evidence: pass · reasoning: warn · decision: warn

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-04 · 3 candidate(s) · 1 funded

_The agent correctly selects ad_13 and supports its creative recommendation with segment data, but the $105 cap and $25 unallocated rely on an unsupported limit not in the authoritative $130 scope cap, so the plan is sound in direction yet questionable on the amount held back._

- _evidence_ (pass): Agent used the single Seattle scope (scope_1179), compared both eligible variants (ad_12, ad_13), excluded ineligible ad_146 (scope_1180), and cited outcome/secondary/video reports for the success event and ≤10% uninstall limit, all within the cutoff.
- _reasoning_ (warn): Both variants tie at $6.41 cost_per_outcome and meet the secondary limit, so choosing ad_13 (it supports the clip/video-segment ask; ad_12 has no media) follows. But the $105 cap and $25 unallocated rest on an 'ad-limit_626' absent from the authoritative figures, which show a $130 scope cap, so that part is unsupported.
- _decision_ (warn): The plan books a valid best cost_per_outcome version that meets the secondary limit and answers the creative ask, but leaves $25 of the $130 budget unallocated with no question-stated or evidence-supported reason to hold money back (scope cap is $130).

### case_237

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-11 · 3 candidate(s) · 1 funded

_The agent correctly books silent ad_23 in London, retains the required first-second gift-promise and search-line wording, and spends the full $135 within scope cap; evidence, reasoning, and the funded plan are all sound._

- _evidence_ (pass): Cites outcome-report_4412/4414 and secondary-report_2149/2150 for the eligible scope_1181 ads (ad_21, ad_23) and excludes ineligible ad_18 (`eligible: false`). Coverage of bookable candidates is complete and the cited records match the authoritative figures.
- _reasoning_ (pass): The question requires a silent placement and a production-note check of the first seconds. ad_23's silent graphic cut with the gift promise and search line is bookable; ad_21's live performer is excluded. Cost per outcome ties at $5.14; both meet `<=8%` secondary, ad_23 wins on 4.55% vs 5.0%.
- _decision_ (pass): Funds the bookable silent placement: full $135 to ad_23 in scope_1181 (London), within the `scope_cap_usd: 135.0`, eligible and under the secondary limit. The question requires no holdback, so the plan answers the ask with the mandated wording retained.

### case_238

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-14 · 2 candidate(s) · 1 funded

_The agent soundly funds ad_97—the lowest cost-per-outcome option meeting the 9-outcome and uninstall-rate thresholds, citing the right reports—though its rationale misstates ad_98's scope cap without affecting the choice._

- _evidence_ (pass): Agent cited outcome-report_2035/2033 and secondary-report_1058/1059 covering both candidates in scope_444, all confirmed and at/before the 2026-10-14 cutoff, including the required success event and secondary metric.
- _reasoning_ (warn): The rule is cost_per_outcome: ad_97 ($6.01) beats ad_98 ($10.92), and both clear 9 confirmed outcomes and the <=10% uninstall limit, so the choice follows. But the rationale's '$130 vs $65' cap claim contradicts the recomputed caps (both $130.0), though immaterial to the decision.
- _decision_ (pass): The client asked whether to commit the last $130 to the best cost_per_outcome option meeting thresholds; ad_97 qualifies (20 outcomes, 7.25% uninstalls, $130 cap) and the plan deploys the full $130 before the 2026-10-18 deadline.

### case_240

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-10 · 4 candidate(s) · 1 funded

_Agent correctly selects the lower-cost eligible variant within its cap, acknowledges missing benchmark data, and allocates the full budget per the objective._

- _evidence_ (pass): Agent used the eligible candidates from candidates_recomputed_from_source (ad_135 and ad_136 in scope_1184) and cited the corresponding outcome and secondary reports (outcome-report_4418, secondary-report_2152, outcome-report_4420, secondary-report_2153). Delivery_2106 was not present in the provided records; agent noted its absence.
- _reasoning_ (pass): Ranking follows the stated cost_per_outcome objective: ad_135 at $5.60/outcome beats ad_136 at $7.09. Both meet the secondary constraint (first_exercise_test_failure_rate ≤12%). Agent correctly answers the benchmark question (no delivery_2106 data available) and identifies where to spend.
- _decision_ (pass): Full $125 allocated to ad_135 in scope_1184, which has allocatable_cap_usd=125, respecting the cap and the objective to minimize cost per outcome. No budget left unallocated contrary to caps.

### case_241

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-20 · 3 candidate(s) · 1 funded

_The agent correctly funds the handoff-compliant general-edition creative (ad_211) within its cap, reports both completed arms, and proposes a single-icon-set follow-up, so evidence, reasoning, and decision all pass._

- _evidence_ (pass): Agent used the eligible scope_1186 records (ad_210, ad_211) from the 2026-02-19 comparison, before the 2026-02-20 cutoff, and cited ab-test_241 plus outcome/secondary reports, including the handoff's no-'for Financial Services' label and ad_211's icon/copy details.
- _reasoning_ (pass): The operative rule is the handoff's general engineering edition, not the cost_per_outcome label; ad_211 is the compliant creative, both arms are reported (68 vs 92 outcomes, $8.21 vs $6.07), and the follow-up varies only the icon set with everything else fixed.
- _decision_ (pass): Funds ad_211 (general edition) at $140, exactly its allocatable cap, leaving $0 unallocated lawfully; respects the single-change follow-up and the question's US engineering guide placement requirement.

### case_242

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-16 · 3 candidate(s) · 1 funded

_The agent soundly funds ad_97 with the required early-access creative, correctly treats cost-per-outcome as a tie resolved by the placement-approval wording rule, and honestly reports that cue-timing's effect on low-intent installs cannot be determined from the available evidence._

- _evidence_ (pass): The agent used the two eligible scope_1188 ads (ad_97, ad_98) and correctly excluded ineligible ad_99 (eligible false, null cap). It cited outcome-report_4433/4435 and secondary-report_2158/2159 matching the recomputed figures, plus get_creative copy and the empty get_comparison. Coverage is relevant and within the cutoff.
- _reasoning_ (pass): Both ads tie at $4.27 cost per fulfilled first app order and both meet the <=10% uninstall limit, so the question's placement-approval rule ("early-access drop wording and visual") breaks the tie; only ad_97 qualifies. The agent correctly refuses to claim moving the cue earlier reduces low-intent installs because get_comparison is empty and the ads differ in copy and visual, so cue timing is not isolated.
- _decision_ (pass): It funds ad_97 the full $130 (its scope cap is $130), keeps the required early-access drop wording and visual, and holds nothing back because the question gives no reason to. It answers all three parts: which ad, what to keep visible, and that the cue-timing effect on low-intent installs cannot be determined.

### case_243

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-21 · 3 candidate(s) · 1 funded

_The agent correctly chose ad_123 in scope_447 as the highest-net-value, return-cap-compliant creative and allocated the full $155 within its scope cap._

- _evidence_ (pass): Cited outcome-report_2043/2045 and secondary-report_1063/1064 covering both eligible scope_447 candidates; ineligible ad_123 scope_448 (eligible=false) is rightly excluded. Agent figures match the authoritative recomputed records.
- _reasoning_ (pass): Ranks eligible, return-cap-compliant candidates by net_value: ad_123 scope_447 ($7,094.28) beats ad_124 scope_447 ($4,574.28); ad_123's 8.0% return rate satisfies the <=8% cap. Conclusion follows from the figures.
- _decision_ (pass): Funds the full $155 to ad_123 scope_447, the highest-net-value eligible creative, within its $155 scope cap; the question sets no hold-back or other budget commitment, so full allocation is proper.

### case_244

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-21 · 3 candidate(s) · 1 funded

_The agent passes all axes: it relies on eligible confirmed pre-cutoff records, correctly attributes the lift to the whole ad_150 variant rather than a single edit, and funds that best cost-per-outcome option in scope_146 within budget and caps._

- _evidence_ (pass): Cites ab-test_244, outcome-report_1160/1162, and secondary-report_642/643 for ad_24 and ad_150 in scope_146; delivery date 2026-01-16 precedes the 2026-02-21 cutoff; correctly excludes ineligible ad_25/scope_147.
- _reasoning_ (pass): Applies cost_per_outcome (lower better): ad_150 $3.10 vs ad_24 $6.73, both meeting the <=8% failed delivery limit. Since two elements changed together, credits the full ad_150 variant rather than a single edit, matching the question's claim-and-repeat ask.
- _decision_ (pass): Funds the best eligible cost_per_outcome option: the full $140 to ad_150 in scope_146, at the scope cap, meeting the secondary limit; excludes ineligible scope_147 and holds nothing back without cause.

### case_245

**Verdict: FAIL** — evidence: FAIL · reasoning: FAIL · decision: warn

Objective `net_value` · budget $150.0 · cutoff 2026-05-15 · 3 candidate(s) · 1 funded

_Agent selected ad_33 scope_449 but failed to cite source for critical signed contribution per order, making net value calculations unsupported._

- _evidence_ (fail): Agent cites outcome and secondary reports but omits citation for signed contribution per order ($10.50/$7.40), which the question explicitly requires and which is absent from recomputed figures.
- _reasoning_ (fail): Net value conclusions rely on signed contribution values not present in authoritative recomputed figures; thus conclusions do not follow from the evidence provided.
- _decision_ (warn): Plan allocates to ad_33 per agent's net value ranking, respecting caps and 'at most one' rule, but the ranking depends on unverified signed contribution inputs.

### case_246

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-08 · 3 candidate(s) · 1 funded

_Agent chose ad_207 for immediate rollout and proposed a valid CTA isolation test, though evidence citation for retention and production clearance was incomplete._

- _evidence_ (warn): Agent used recomputed candidates and cited source records for primary/secondary metrics, but introduced retention percentages not found in cited evidence_refs and omitted production clearance check.
- _reasoning_ (pass): Agent correctly selected lower cost-per-outcome variant (ad_207) meeting secondary limit, identified video-CTA confound, and proposed a clean CTA-only follow-up test aligning with question constraints.
- _decision_ (pass): Full $125 allocation to ad_207 respects its allocatable cap and objective; follow-up test holds all other elements fixed as required.

### case_247

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $120.0 · cutoff 2026-08-27 · 3 candidate(s) · 1 funded

_The agent correctly applied the question's per-dollar projection formula, chose ad_132 scope_451 (17 vs 12 outcomes), and lawfully left $13 unallocated because only one block may be booked._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_132', 'scope_451') at 98.0 while ('ad_131', 'scope_451') at 140.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent cited outcome and secondary reports for both eligible Texas blocks (ad_131 and ad_132 in scope_451), matching the recomputed figures. Two vague refs add nothing, but the decision-relevant evidence is covered.
- _reasoning_ (pass): The question's rule is floor(quoted/spend × outcomes): ad_131 → 12, ad_132 → 17; both pass the ≤10% secondary limit. The agent ranked by this stated formula, not outright outcomes, so the flagged "misranking" warning is unfounded.
- _decision_ (pass): Booking at most one block, ad_132 at $107 (within its $107 allocatable cap) projects 17 outcomes versus 12, and $13 stays unallocated lawfully since no second block may be booked. This matches the objective.

### case_249

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-05 · 6 candidate(s) · 1 funded

_The agent correctly rolls out ad_193 on cost per outcome within budget and the uninstall limit, but overstates that the test isolated only the CTA given differing arm playback windows and a contradictory 4-second versus 10-second playback account._

- _evidence_ (pass): Used the eligible scope_792 records (ad_192/ad_193) reported 2026-06-04, before the 2026-06-05 cutoff, and cited ab-test_249, delivery_1531/1532, outcome and secondary reports; excluded ineligible ad_12/ad_13. Coverage is relevant and cited.
- _reasoning_ (warn): ad_193's lower cost_per_outcome ($15.62 vs $21.19) and passing uninstall rate follow from the figures, but the claim that only the CTA changed is contradicted by arm playback windows of 0-3 vs 0-10, and a 4-second cap is incoherently paired with a 10-second playback.
- _decision_ (pass): Funds ad_193, the lower cost_per_outcome arm, with the full $130 within the $130 scope cap; both arms meet the <=10% uninstall limit, and the rollout holds cue/audience/placement/offer/destination/CTA fixed, reserving only CTA timing for the follow-up test.

### case_250

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-16 · 3 candidate(s) · 1 funded

_The agent soundly identifies ad_161's creative as the validated winner, correctly limits repetition to eligible scope_175, and fully allocates the $130 budget within scope cap while meeting the no-show constraint._

- _evidence_ (pass): Agent used the authoritative recomputed records for the eligible scope_175 arms (ad_161, ad_54), excluded ineligible scope_176 (ad_55), and cited ab-test_250 plus outcome/secondary reports confirming spend, outcomes, and <=20% no-show rates.
- _reasoning_ (pass): Lower cost per outcome is the operative rule; ad_161 ($3.88) beats ad_54 ($8.82) and both meet the no-show cap. The held-fixed, randomized A/B design supports attributing the gain to the tested creative, so the conclusion follows.
- _decision_ (pass): Funds the lowest cost-per-outcome eligible creative (ad_161) in the only eligible scope (scope_175), allocating the full $130 within the $130 scope cap, meeting the secondary limit, with nothing held back contrary to the question.

### case_251

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-08 · 3 candidate(s) · 1 funded

_The agent correctly cites pre-cutoff A/B evidence, ranks eligible variants by cost_per_outcome with the secondary limit met, and funds ad_183 in Northeast within budget, so the decision to apply the edit before the next flight is sound._

- _evidence_ (pass): The agent cites ab-test_251 (reported 2026-05-01, before the 2026-05-08 cutoff) plus outcome and secondary reports for ad_127 and ad_183 in scope_235, matching the authoritative recomputed figures. Ineligible ad_128 (scope_236) is correctly excluded; coverage is relevant and complete for the eligible Northeast scope.
- _reasoning_ (pass): The ranking follows the question's cost_per_outcome rule: ad_183 ($3.70) beats ad_127 ($6.09). Both meet the <=10% substitution limit (8.77% vs 8.79%) and are confirmed as of cutoff, so the conclusion to apply the edit follows from the figures.
- _decision_ (pass): The plan funds the eligible, lowest-cost-per-outcome variant (ad_183 in scope_235) with the full $160 budget, respecting the $160 scope cap and secondary limit, and answers the client's question to apply the edit in Northeast before the next flight/deadline.

### case_253

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_Funding ad_67 with the full $145 is sound and meets the client's cost-per-outcome objective and gates, though the rationale wrongly cites a $72 ceiling for ad_68 that the source figures do not show._

- _evidence_ (pass): Cites outcome and secondary reports for both ad_67 and ad_68 in scope_453, covering confirmed fulfilled orders, spend, and cancellation rates; records are relevant to the featured-multipack objective and cited within the cutoff.
- _reasoning_ (warn): Applies the >=11 confirmed-outcome gate and <=8% cancellation limit, then ranks by cost per outcome ($4.75 vs $8.03) to select ad_67. But it claims ad_68 has a $72 ad-specific ceiling, which the authoritative scope_cap ($145) does not support.
- _decision_ (pass): Commits the full $145 to ad_67, the lowest confirmed cost per outcome ($4.75) that clears the 11-outcome gate and the <=8% cancellation limit, answering the commit-today question before the 2026-12-19 deadline.

### case_254

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-05 · 2 candidate(s) · 1 funded

_Agent correctly identifies only ad_128 meets the 11-outcome threshold and secondary limit, allocates up to its $80 cap, and leaves remainder unallocated as no other eligible option qualifies._

- _evidence_ (pass): Agent cites source reports for both candidates (outcome-report_2070, 2069; secondary-report_1074, 1075) confirming pending vs confirmed outcomes and substitution rates within limit, all at or before 2026-05-05 cutoff.
- _reasoning_ (pass): Agent correctly applies 11-outcome threshold: ad_128 has 13 confirmed outcomes, ad_127 pending. Respects allocatable_cap_usd of $80 for ad_128. Leaves $80 unallocated as no other candidate meets threshold. Conclusions follow from recomputed figures.
- _decision_ (pass): Plan allocates $80 to ad_128 (only candidate with ≥11 confirmed outcomes and secondary limit met) and leaves $80 unallocated due to cap, answering 'Can we commit $160?' with a lawful partial commitment.

### case_255

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-10 · 6 candidate(s) · 1 funded

_Agent correctly identifies ad_61 in scope_798 as the most efficient qualified delivery, supports it with cited evidence, and allocates the full budget within the cap._

- _evidence_ (pass): Agent cites source reports for both eligible candidates (ad_58 and ad_61 in scope_798) with matching spend, outcomes, and secondary rates from recomputed data. Only scope_798 has eligible=true; coverage is complete and relevant.
- _reasoning_ (pass): Ranking by cost_per_outcome (spend/qualifying_outcomes) matches objective_label. ad_61 at $2.79 vs ad_58 at $6.42; both meet ≤12% failure rate. Agent explains ad variant breakdown drives efficiency difference, answering the question's request.
- _decision_ (pass): Full $135 allocated to ad_61 in scope_798, the most efficient qualified delivery, within its allocatable_cap_usd of $135. No holdback required; plan follows the client's objective exactly.

### case_256

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-18 · 3 candidate(s) · 2 funded

_Agent correctly selects ad_86 in both markets based on confirmed delivery-level cost per outcome and secondary compliance, funds to allocatable caps, and leaves remaining budget unallocated._

- _evidence_ (pass): Agent cites the confirmed delivery reports (outcome-report_3248, 3250, 3252) and secondary reports for all three candidate rows, plus the planning deck (outcome-report_3253) referenced in the question. All sources are at or before the cutoff and match the recomputed figures.
- _reasoning_ (pass): Agent ranks by confirmed cost_per_outcome (lower is better) and checks the ≤10% delivery failure rate limit in each market, exactly as the account note instructs to use delivery-level results. ad_86 beats ad_85 in scope_800 ($4.08 vs $5.71) and is the only option in scope_801; both meet the secondary limit.
- _decision_ (pass): Plan funds ad_86 up to its allocatable_cap_usd in both approved markets ($60 + $35 = $95), respects the cap constraint, and leaves $25 unallocated because funding ad_85 would worsen the primary metric. This follows the client's cost_per_outcome objective and the account note.

### case_257

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-17 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_63—the only eligible ad meeting the Battle Royale first-session explainer requirement—at full budget, ties on cost per outcome with ad_64, and honestly finds no evidence that plainer first-session explanation would improve opens._

- _evidence_ (pass): Cited confirmed outcome and secondary reports for ad_63 and ad_64 within the cutoff, plus describe_creative for ad_63, and correctly excluded ineligible ad_164. Coverage is relevant to the placement constraint and cost-per-outcome question.
- _reasoning_ (pass): Both ads tie at $7.75 cost per eligible first app open and both meet the <=5% rejection limit, so the placement constraint (Battle Royale first-session explainer) decides; only ad_63 satisfies it. The plain-language question is answered honestly: the ads differ in multiple elements, so no isolated comparison exists.
- _decision_ (pass): Funds ad_63 with the full $140 at its scope cap, keeps the Battle Royale explainer visible in copy and creative as required, and allocates nothing elsewhere, matching the cost_per_outcome objective and the hard creative constraint with no budget directed to be held back.

### case_258

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-22 · 3 candidate(s) · 2 funded

_The agent correctly identifies ad_108 as the superior creative in both markets, allocates up to each scope's cap, and respects all constraints._

- _evidence_ (pass): Agent cites six source reports matching the three recomputed candidates; all figures align with authoritative recomputed data (spend, outcomes, secondary rates, caps) and are dated before the 2026-10-22 cutoff.
- _reasoning_ (pass): Ranking by cost_per_outcome (the stated objective) selects ad_108 in scope_802 ($6.04) over ad_107 ($9.66) and funds ad_108 in scope_803 ($14.67) as the only option; respects shared scope cap and secondary limit; account note to use available room where results support it is followed.
- _decision_ (pass): Plan funds ad_108 in both approved markets up to their allocatable caps ($70 + $35 = $105), leaving $35 unallocated due to cap constraints; answers which version, where, and how much; no budget overcommitment.

### case_260

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-19 · 3 candidate(s) · 1 funded

_Funding ad_47 is sound, but the follow-up test for ad_46 rests on treating an unsettled pending cohort as a settled zero, so the reasoning is defensible yet not firmly established._

- _evidence_ (pass): Agent used the eligible records (ad_46 scope_457 pending; ad_47 scope_457, 36 outcomes on $190.41), correctly excluded ineligible scope_458, and cited outcome and secondary reports matching the recomputed figures as of the cutoff.
- _reasoning_ (warn): The cost_per_outcome ranking (ad_47 at $5.29, the only confirmed outcome) and the $60 cap allocation follow the figures. But the follow-up test for ad_46 calls a pending cohort a settled count of zero even though it is unsettled and settles on 2026-08-23, after the 2026-08-22 decision deadline, so the account note's condition is not clearly established.
- _decision_ (pass): The plan commits $60 to the sole confirmed, limit-compliant performer (ad_47, $5.29 per outcome, secondary 5.31 percent within the 8 percent limit) within its cap and holds the remaining $60 because no other eligible candidate has confirmed outcomes, respecting the $120 budget and the cost_per_outcome objective.

### case_261

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-28 · 3 candidate(s) · 2 funded

_The agent correctly identifies ad_05 as the verified creative, funds it at full caps in both markets per delivery-level evidence, and leaves budget unallocated only due to cap limits._

- _evidence_ (pass): The agent cites seven source reports covering all three candidates' outcomes, rejection rates, and the planning deck attribution, all dated before the 2026-01-28 cutoff. Coverage is complete and relevant.
- _reasoning_ (pass): The agent ranks by cost per confirmed eligible kit request (lower better), matching the objective_label and question intent; it correctly resolves the planning deck's misattribution to ad_01 by using verified fulfillment logs for ad_05, and applies the account note to fund at full allocatable caps in both markets where delivery results support it.
- _decision_ (pass): The plan funds ad_05 in both approved markets (scope_804 at $60, scope_805 at $35) up to their allocatable caps, respecting the ≤12% rejection rate limit and the instruction to use available room where delivery-level results support it; the $25 unallocated remainder is lawful given cap constraints.

### case_263

**Verdict: FAIL** — evidence: pass · reasoning: FAIL · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-07 · 3 candidate(s) · 1 funded

_Evidence is sound and the funded allocation is correct, but the agent incorrectly asserts the creative test fits within the remaining $68 when its own figures show a $135 cost._

- _evidence_ (pass): Agent cites correct source reports (outcome-report_2090, secondary-report_1082, outcome-report_2089, secondary-report_1083) dated at or before 2026-04-07, matching recomputed figures for qualifying outcomes, spend, and secondary rates.
- _reasoning_ (fail): Agent claims the proposed A/B test fits the budget (fits_budget: true) but the test's estimated_cost_usd is 135.0 while available_for_test_usd is only 68.0, a direct contradiction; the equal-split decision rule requires $135 total, exceeding the remaining budget.
- _decision_ (pass): Funded plan allocates $67 to ad_61 in scope_459, exactly its allocatable_cap_usd, and leaves $68 unallocated; this respects the caps and answers 'what can we commit now' with confirmed evidence.

### case_264

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-18 · 2 candidate(s) · 2 funded

_Agent allocates the full $140 shared cap across both ads per their limits, cites confirmed delivery evidence, and proposes a valid A/B test in the Canadian scope to isolate the finance-specific creative effect._

- _evidence_ (pass): Agent uses the 2026-02-17 shared cap ($140) and each ad's allocatable_cap_usd (80, 60) from recomputed source records; cites four outcome/secondary reports matching the candidates. Coverage is complete and timely.
- _reasoning_ (pass): Allocation respects the shared cap and individual caps; both ads meet secondary metric. Creative test correctly proposes a new general variant in scope_1401 to isolate finance-specific copy, though comparison description loosely references ad_24 (in scope_1400) instead of a new variant.
- _decision_ (pass): Plan allocates the full $140 within caps, answers the budget question, and includes a test design that addresses the creative question while holding audience, placement, and offer constant.

### case_265

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-14 · 3 candidate(s) · 2 funded

_Agent correctly selects the lowest cost-per-outcome creative per market, respects return-rate limits and scope caps, and allocates $110 of $150 budget._

- _evidence_ (pass): Agent cites six source reports covering all three ad×scope candidates, matching the recomputed figures and the as-of date. All required metrics (qualifying outcomes, return rates) are referenced.
- _reasoning_ (pass): Agent ranks by cost per outcome (lower better) within each scope, respects the ≤10% return-rate limit, and allocates up to each scope's cap. The choice to fund ad_33 in scope_808 and ad_34 in scope_809 follows the 'available room in each approved market' instruction.
- _decision_ (pass): Plan funds the best-performing creative in each market up to its allocatable cap ($75 + $35 = $110), leaving $40 unallocated because scope caps are binding. This obeys the caps and the directive to use room where results support it.

### case_266

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-14 · 3 candidate(s) · 2 funded

_The agent soundly funds the best creative per market within caps, leaves $30 unallocated with no eligible placements left, and cites the authoritative recomputed records._

- _evidence_ (pass): Cites recomputed outcome and secondary reports for all three candidates (spend, outcomes, no-show rates, caps). Four refs are vague 'cited by the plan' entries, but the decision-relevant records are covered.
- _reasoning_ (pass): Applies the question's per-market rule: in scope_810, ad_54 ($7.02) beats ad_55 ($13.04); in scope_811 only ad_55 is eligible. All meet the <=20% no-show limit. The flagged 'misranking' misreads 'in each approved market' as a global ranking.
- _decision_ (pass): Funds ad_54/scope_810 $65 and ad_55/scope_811 $35, totaling $100 of $130; $30 unallocated because no other eligible placements exist. Caps and the account note are respected.

### case_267

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-21 · 3 candidate(s) · 1 funded

_The agent soundly selects ad_47: tied best cost_per_outcome, passes the secondary limit, and uniquely satisfies the stated placement-approval creative requirement, with the full $120 allocated in scope_1194._

- _evidence_ (pass): The agent used the authoritative recomputed records for the two eligible ads (ad_46, ad_47 in scope_1194), correctly excluded ineligible ad_49, and cited outcome and secondary reports matching the figures. Coverage is relevant and within the cutoff.
- _reasoning_ (pass): ad_46 and ad_47 tie on cost_per_outcome ($3.88) and both meet the failed_guide_delivery_rate <= 8% limit. The agent applies the question's stated placement-approval rule (creative must use the cost-and-capacity sizing guide message) to select ad_47, confirmed by the cited copy. The conclusion follows.
- _decision_ (pass): The plan funds ad_47 with the full $120 budget, within the $120 scope cap, meeting the secondary limit and the creative requirement. The question gives no reason to hold back budget, so full allocation serves the cost_per_outcome objective.

### case_268

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-13 · 3 candidate(s) · 1 funded

_The agent correctly rolled out ad_203 as the lower cost-per-outcome creative, cited the pre-cutoff A/B test with specific segment, image, and copy details, allocated the full $130 within ad_203's cap while excluding ineligible ad_141, and proposed a compliant single-change follow-up test._

- _evidence_ (pass): Agent used the two eligible scope_1196 records (ad_202, ad_203), excluded ineligible ad_141, and cited the ab-test_268 comparison reported 2026-11-12, before the 2026-11-13 cutoff, plus outcome and secondary reports with segment timestamps and CTA copy.
- _reasoning_ (pass): ad_203's $6.55 cost per outcome beats ad_202's $8.92 with 64 versus 47 qualifying outcomes, and both arms meet the <=12 percent failure-rate limit, so the cost_per_outcome ranking and the one video-window change follow from the figures; both arms and the held-fixed elements are reported.
- _decision_ (pass): The plan funds the lowest cost-per-outcome eligible creative, ad_203, up to its $130 scope cap, excludes ineligible ad_141, respects the secondary limit, and holds cue, audience, placement, offer, destination, and CTA fixed outside the proposed change; the question requires no withholding.

### case_270

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-25 · 6 candidate(s) · 1 funded

_The agent correctly put the full $135 into ad_102/scope_812—the lowest cost-per-outcome ($8.92) eligible, limit-compliant, allocatable option—while properly excluding scope_813 ($7.04 but $0 cap) and ineligible scope_814._

- _evidence_ (pass): Cited outcome and secondary reports for all eligible, allocatable candidates (ad_102/ad_101 in scope_812 and scope_813); ineligible scope_814 rows are correctly excluded from spend consideration. Coverage is relevant and complete for the decision.
- _reasoning_ (pass): Rule: lowest cost_per_outcome among qualified, eligible, allocatable candidates. ad_101/scope_813 ($7.04) is excluded by its $0 scope cap; among allocatable candidates ad_102/scope_812 ($8.92) beats ad_101/scope_812 ($19.12). The conclusion follows, and the self-flag is resolved by the cap.
- _decision_ (pass): Funds the full $135 to ad_102/scope_812 at its $135 cap, the most efficient qualified allocatable delivery ($8.92, cancellation 5.08% <= 8%). Unallocated $0; respects budget, cap, and secondary limit, matching the cost_per_outcome objective.

### case_272

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly selects ad_11 in scope_463 as the max confirmed-outcomes, limit-compliant choice for the full $125, using the right eligible records and sound reasoning._

- _evidence_ (pass): Agent used the two eligible, cutoff-valid scope_463 records (ad_09: 143; ad_11: 195 confirmed net fulfilled units) and cited outcome-report_2105/2104 and secondary-report_1088/1089; it correctly excluded ineligible scope_464. Core decision evidence is covered and cited.
- _reasoning_ (pass): Under max_confirmed_outcomes, among eligible, limit-compliant candidates ad_11 scope_463 (195) beats ad_09 scope_463 (143); identical spend and $125 cap make the cost-per-outcome ranking equivalent, so funding ad_11 maximizes confirmed units, and both meet late_gift_fulfillment_rate <= 6%.
- _decision_ (pass): Plan puts the full $125 (the cap) on ad_11 scope_463, leaves $0 unallocated, respects the secondary limit (4.17% <= 6%), and commits nothing elsewhere, matching max_confirmed_outcomes with no reason to hold back.

### case_273

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-20 · 4 candidate(s) · 1 funded

_The agent correctly rejected delivery_2128 as a benchmark, applied the ≤8% late-delivery filter, ranked eligible scope_1199 candidates by net contribution, and allocated the full $125 to ad_50 at its cap._

- _evidence_ (pass): The agent used the authoritative recomputed candidates, considered all four, excluded the ineligible/unavailable ones (ad_50 scope_1198, ad_51 scope_1200), and cited outcome and secondary reports for both eligible scope_1199 ads; no post-cutoff data appears.
- _reasoning_ (pass): Net contribution = 26 × qualifying outcomes − spend; ad_50 ($5,451) exceeds ad_51 ($3,787), both meet late_gift_delivery_rate ≤ 8%, so the ranking and full $125 allocation to ad_50 follow the question's net-value rule and secondary constraint.
- _decision_ (pass): The plan funds the highest-net eligible candidate meeting the delivery limit at its $125 cap, deploys the entire budget, and honors no holdback or competing commitment, matching the net-contribution objective.

### case_274

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-31 · 4 candidate(s) · 1 funded

_The agent correctly used eligible confirmed scope_1202 records, ranked by cost per outcome (ad_01 $6.30 beats ad_05 $8.40, both under the 12% rejection limit), and allocated the full $120 to ad_01; all three axes pass._

- _evidence_ (pass): Based the decision on the authoritative eligible, confirmed scope_1202 records (ad_01, ad_05) and cited outcome-report_4472/4474 plus secondary-report_2176/2177. It correctly noted delivery_2132 is not in the eligible set. A few 'cited by the plan' refs are vague but non-decisive.
- _reasoning_ (pass): Applies the cost_per_outcome rule (lower is better): ad_01 $6.30 vs ad_05 $8.40 per confirmed eligible kit request, both with rejection rates (9.09%, 9.23%) under the <=12% limit. Ranking and confirmed-once counting match the question's rule.
- _decision_ (pass): Funds the lowest cost-per-outcome eligible candidate, ad_01 in scope_1202, with the full $120 at the $120 scope cap, within budget and meeting the secondary limit. Matches the cost_per_outcome objective.

### case_275

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-26 · 3 candidate(s) · 1 funded

_The agent correctly cites the eligible scope_257 records, applies the cost_per_outcome rule with the no-show cap, and funds ad_76 up to the $130 scope cap while holding back the rest._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for an ad cites no timestamp, image detail or line of copy

- _evidence_ (pass): Cites outcome-report_1494/1496 and secondary-report_816/817 for the two eligible scope_257 ads (ad_75, ad_76), matching the authoritative recomputed figures; correctly excludes ineligible ad_76 scope_258. Coverage is complete for the spend decision.
- _reasoning_ (pass): Ranks by cost_per_outcome (ad_76 $6.32 vs ad_75 $10.00) and applies the no-show limit (ad_75 33.33% fails ≤18%; ad_76 13.64% passes), matching the question's cost_per_outcome rule; links ad_76's edge to its 'Book Now' CTA.
- _decision_ (pass): Funds ad_76 scope_257 to the $130 cap, leaving $25 unallocated; excludes ad_75 (fails no-show limit) and ineligible scope_258. The plan honors the cost_per_outcome objective, the secondary constraint, and the scope cap.

### case_276

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-21 · 3 candidate(s) · 1 funded

_The agent soundly funded ad_46: it ties ad_47 on cost per outcome and passes the delivery limit, but only ad_46 meets the required AI factory/infrastructure messaging and visibly shows the audience, so the full $120 within the scope cap is correct._

- _evidence_ (pass): The agent cited outcome and secondary reports for ad_46 and ad_47, the two eligible scope_1204 candidates, matching the authoritative recomputed figures (4.45 cost per outcome; 5.0% and 6.12% delivery failure rates). It correctly excluded ineligible ad_49. Citations are relevant and coverage is complete for the funding decision.
- _reasoning_ (pass): Both ads tie on cost_per_outcome ($4.45) and both pass failed_guide_delivery_rate <= 8%, so the agent correctly applied the question's placement-approval rule—creative must use "AI factory build and infrastructure guide message"—as the tiebreaker, choosing ad_46 and rejecting ad_47. Budget, scope cap, and confirmed outcomes are all respected.
- _decision_ (pass): The plan funds ad_46 with the full $120, exactly at its scope_1204 cap of $120, with $0 unallocated. No holdback is required by the question, and ad_46 is the only creative satisfying the placement-approval messaging and visibly showing the target audience, so the funded plan matches the objective.

### case_277

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-15 · 4 candidate(s) · 1 funded

_The agent correctly allocates to the lowest-cost eligible variant and acknowledges the requested benchmark is not in the case evidence._

- _evidence_ (pass): The agent cited the recomputed source reports for the two eligible candidates (ad_139 and ad_140 in scope_1207) and correctly noted delivery_2139 is absent from the case evidence.
- _reasoning_ (pass): The allocation ranking follows the cost_per_outcome objective (lower is better) and respects the secondary failure-rate limit; the benchmark conclusion follows from delivery_2139's absence in the provided data.
- _decision_ (pass): The full $130 is allocated to ad_139 in scope_1207 at its allocatable cap, which minimizes cost per outcome among eligible options and meets all constraints.

### case_281

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-06 · 3 candidate(s) · 1 funded

_The agent correctly cites confirmed records, applies the cost_per_outcome rule to fund only ad_136, holds the unallocated amount because no other eligible candidate has outcomes, and triggers the ad_135 follow-up test exactly as the account note requires._

- _evidence_ (pass): The agent cites outcome-report_2125 (ad_135 scope_469: 0 qualifying outcomes on $440.28), outcome-report_2123 (ad_136: 44 outcomes on $522.84), and secondary reports 1097/1098, matching the recomputed confirmed figures and using eligible in-scope records at or before the cutoff.
- _reasoning_ (pass): Under the cost_per_outcome rule, ad_135's zero confirmed outcomes make cost_per_outcome unavailable, so it cannot be ranked or funded; ad_136's $11.88 per outcome (44 outcomes) is the only computable eligible result, and both meet the <=12% secondary limit. The conclusions follow from the figures.
- _decision_ (pass): The plan commits $62 to ad_136, the sole eligible candidate with confirmed outcomes and a passing secondary rate, holds $63 because no other eligible candidate has outcomes, and recommends the ad_135 follow-up test exactly per the account note's settled-count-zero condition, respecting the objective.

### case_282

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $150.0 · cutoff 2026-05-15 · 3 candidate(s) · 1 funded

_The agent correctly found both reservations eligible and positive, ranked them by net value, and funded the stronger option (ad_34) within the at-most-one rule._

- _evidence_ (pass): Agent used the two eligible signed reservations (ad_33 and ad_34 in scope_471) from the authoritative recomputed figures, excluded the ineligible ad_33 scope_472, and cited outcome and secondary reports for each, matching the question's two-reservation comparison.
- _reasoning_ (pass): Agent applied the question's formula exactly: floor(150 × outcomes per dollar) projected outcomes, then outcomes × (contribution − $0.65) − $150. Both pass the ≤10% return ceiling (7.63%, 7.25%), both are net positive, and ad_34 ($68.75) ranks above ad_33 ($21.20) on net_value.
- _decision_ (pass): Funds ad_34 at the full $150 cap with $0 unallocated, respecting the at-most-one and full-budget-alternative rules. Since both are positive, holding money back is not required; ad_34 is the stronger net contribution, matching the net_value objective.

### case_283

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-28 · 3 candidate(s) · 1 funded

_The agent soundly funds the lowest cost-per-outcome eligible ad (ad_41, scope_1210) within budget and the return-rate limit, cites the eligible records and the Pixel HiLight detail, so all three axes pass._

- _evidence_ (pass): Uses the two eligible scope_1210 records (ad_41, ad_42) cited to outcome/secondary reports, excludes the ineligible scope_1211 row, and takes delivery_2143 as the peer reference; coverage matches the authoritative recomputed set.
- _reasoning_ (pass): Ranks by cost_per_outcome (the stated objective): ad_41 $6.92 beats ad_42 $9.44, both satisfy the ≤10% return-rate cap, and the full $160 stays within ad_41's $160 scope cap.
- _decision_ (pass): Funds ad_41 scope_1210 with the entire $160, the lowest-cost eligible option that meets the secondary limit; no instruction to hold back or commit elsewhere is violated.

### case_285

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-21 · 4 candidate(s) · 1 funded

_Agent correctly funds top net-value candidate but fails to assess delivery_2147 as instructed benchmark._

- _evidence_ (pass): Agent used authoritative recomputed candidates (scope_1213) and cited source reports; delivery_2147 not present in case data so could not be used as reference.
- _reasoning_ (warn): Agent answered spending question correctly by net value ranking but did not evaluate delivery_2147 as requested benchmark, only noting its absence from eligible candidates.
- _decision_ (pass): Plan allocates full $155 to ad_123 in scope_1213, maximizing net contribution ($7,162) within allocatable cap and meeting return-rate constraint.

### case_287

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-23 · 4 candidate(s) · 1 funded

_The agent soundly funds the lowest-cost eligible placement meeting the secondary cap, though it could not use the required delivery_2151 reference extract and cited some sources vaguely._

- _evidence_ (warn): The agent cites specific outcome/secondary reports for the two eligible candidates and uses the authoritative recomputed records, but the question required delivery_2151 as the reference extract, which the agent notes is absent (only 2148/2149 present), and several evidence refs are vague 'cited by the plan' entries.
- _reasoning_ (pass): Both eligible candidates meet the secondary cap (<=10%), and the agent correctly ranks them by cost per verified outcome (ad_72 scope_1216 $5.52 vs ad_71 scope_1217 $7.53), so the lowest-cost eligible placement is chosen per the question's cost_per_outcome objective.
- _decision_ (pass): The full $150 is allocated to ad_72 scope_1216, the eligible candidate with the lowest cost per verified outcome ($5.52) that meets the invalid-code-rate cap (<=10%), within its $150 scope cap and the $150 budget.

### case_288

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-15 · 4 candidate(s) · 1 funded

_The plan correctly funds the lowest cost-per-outcome eligible option (ad_28, scope_1220) within the secondary limit, but evidence handling is questionable because the requested delivery_2155 extract is not used and several citations are empty._

- _evidence_ (warn): Core eligible records (ad_28/ad_29 in scope_1220) are cited to matching reports, but the question specifically directs delivery_2155, which the agent does not use and claims is absent (unverifiable from the figures, which lack delivery IDs), and three evidence refs are empty ('cited by the plan' with no detail).
- _reasoning_ (pass): Among eligible candidates meeting the <=10% transfer-failure limit, the agent ranks by cost per qualifying household (ad_28 $5.40 vs ad_29 $6.66) and selects the lower, matching the question's cost_per_outcome rule; the conclusions follow from the confirmed figures.
- _decision_ (pass): The full $145 is committed to ad_28 in scope_1220 at its $145 cap, the lowest cost-per-outcome eligible option that meets the secondary limit; the question gives no reason to hold funds back, so full allocation is appropriate.

### case_289

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-09 · 6 candidate(s) · 1 funded

_The agent correctly funds ad_136 in scope_822—the lowest cost-per-outcome eligible, limit-compliant placement—at the full $125 cap, while honoring the $0 scope_821 cap and the device/platform breakdown that drives the choice._

- _evidence_ (pass): Cited outcome and secondary reports for all four eligible scope_821/822 placements, matching the authoritative figures; ineligible scope_823 rows need no citation. Coverage of the records driving the eligible, limit-compliant choice is complete and relevant.
- _reasoning_ (pass): Ranked by cost_per_outcome among eligible, limit-compliant placements: ad_136/scope_822 at $3.11 is lowest, beating ad_135/scope_822 ($6.78). Correctly identifies device/platform (desktop/web vs mobile/iOS) as the breakdown that matters and applies the <=12% failure filter.
- _decision_ (pass): Funds the single most efficient qualified placement, ad_136 in scope_822, with the full $125 at its $125 cap. Respects the $0 scope_821 cap (money held back there) and the secondary limit; matches the cost_per_outcome objective.

### case_290

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-06 · 2 candidate(s) · 1 funded

_The agent correctly identified that only ad_128 can absorb additional spend ($80), ad_127 is capped at zero additional spend, and the remaining $80 must stay unallocated—so the plan is lawful and answers the question._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_128', 'scope_825') at 7.21 while ('ad_127', 'scope_824') at 5.41 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent drew on the authoritative candidates_recomputed_from_source for both eligible pairs (ad_127/scope_824, ad_128/scope_825) and cited four confirmed evidence refs (outcome-report_3329/3331, secondary-report_1651/1652) within the 2026-05-06 cutoff; candidate coverage is complete and relevant.
- _reasoning_ (pass): ad_127's allocatable_cap_usd is 0.0, so no new spend is lawful there despite its $5.41 cost per outcome; ad_128 has $80 allocatable capacity and meets the <=10% substitution limit (7.59%), making $80 the only fundable additional spend. The misranking flag is misplaced—the question asks what additional spend can actually be used, and the cap binds.
- _decision_ (pass): The plan funds the only placement with remaining allocatable capacity (ad_128, $80) and leaves $80 unallocated because no eligible pair has remaining capacity, honoring the rule that no candidate may exceed allocatable_cap_usd and that unallocated budget may be the only lawful outcome.

### case_291

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $160.0 · cutoff 2026-05-07 · 3 candidate(s) · 1 funded

_The agent correctly reserved the full $160 for ad_128 in scope_475, the eligible option with the highest positive projected net value that also meets the under-10-percent featured-bar substitution cap._

- _evidence_ (pass): The agent used the two eligible in-scope records (ad_127 and ad_128 in scope_475, each with a $160 scope cap and substitution rate under 10 percent), excluded the ineligible scope_476 record, and cited outcome and secondary reports for both within the cutoff.
- _reasoning_ (pass): The rationale applies the reservation-price rule (project whole outcomes from $160, round down, net of the $0.65 incentive and $160 price) and ranks ad_128 ($88.40) over ad_127 ($49.30); both pass the under-10-percent substitution test. The decision_metrics net values use a different spend basis but leave the ranking and selection unchanged.
- _decision_ (pass): ad_128 has positive projected net value, so the agent reserved the full $160 for it in scope_475 (the $160 cap), using at most one reservation and allocating only because net value is positive.

### case_293

**Verdict: FAIL** — evidence: pass · reasoning: FAIL · decision: FAIL

Objective `max_confirmed_outcomes` · budget $120.0 · cutoff 2026-06-02 · 3 candidate(s) · 2 funded

_The agent used the right records and caps, but applied the 10% uninstall limit per-option instead of to the combined rollout, overlooked Seattle+Boston (20 orders at exactly 10%), and funded a suboptimal 17-order bundle, so it fails the maximize-orders objective._

- _evidence_ (pass): The agent cited the three authoritative recomputed records (ad_13/scope_291, ad_12/scope_292, ad_12/scope_291) with matching outcome and secondary reports, and its allocations respect the allocatable caps ($42 <= $62; $58 <= $64). Record choice and citation are adequate.
- _reasoning_ (fail): The agent tested the 10% uninstall limit option-by-option (dropping Seattle at 15%) rather than on the combined rollout, and never scored Seattle+Boston: $120, 20 orders, 4 uninstalls/40 installs = 10% (<=10, passes), which dominates the bundle's 17 orders. The ranking and conclusion do not follow from the figures.
- _decision_ (fail): The funded bundle yields 17 orders and leaves $20 unallocated, but Seattle+Boston spends all $120, respects both allocatable caps ($60 <= $62; $60 <= $64), delivers 20 orders, and sits exactly at 10% uninstalls (<=10). It does not maximize the objective, so the plan is wrong.

### case_294

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-14 · 3 candidate(s) · 1 funded

_The agent correctly identifies that only the combined creative change, not a single edit, can be claimed, funds the lower cost-per-outcome ad_152 in the eligible scope_150 within its cap, and excludes ineligible scope_151._

- _evidence_ (pass): Agent used the two eligible scope_150 arms (ad_28, ad_152) from ab-test_294 reported 2026-03-11, before the 2026-03-14 cutoff, excluded ineligible scope_151 (ad_29), and cited outcome and secondary reports for both arms. Coverage matches the eligible records.
- _reasoning_ (pass): Both arms meet the <=10% transfer-failure limit; ad_152's $3.84 cost_per_outcome beats ad_28's $7.97, matching the cost_per_outcome objective. Because the test changed the opening line and CTA together, the conclusion that only the combination, not a single edit, can be claimed follows from changed_elements/held_fixed.
- _decision_ (pass): Funds ad_152 in scope_150 with the full $145, exactly its scope cap, the lowest cost_per_outcome among eligible arms that both meet the secondary limit. No instruction to hold money back or commit elsewhere; scope_151 is ineligible, so repeating in scope_150 is correct.

### case_295

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-30 · 6 candidate(s) · 1 funded

_The agent soundly chose ad_01 in scope_828 as the most efficient qualified delivery, cited the eligible records, applied the cost-per-outcome rule and rejection-rate cap, and allocated the full $120 budget within the scope cap._

- _evidence_ (pass): The agent used only the eligible records (ad_01 and ad_05 in scope_828) and cited outcome and secondary reports for them; ineligible scopes were correctly excluded. Two refs are vague, but the decision-critical citations are specific.
- _reasoning_ (pass): It ranked by cost_per_outcome (3.71 vs 7.00), applied the <=12% rejection-rate filter, and identified the correct breakdown: confirmed eligible kit requests after fulfillment. The conclusion follows from the authoritative figures.
- _decision_ (pass): It funds the most efficient qualified scope (ad_01/scope_828) with the full $120, exactly at its $120 cap, leaving nothing unallocated and respecting the budget and secondary limit.

### case_296

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-17 · 2 candidate(s) · 1 funded

_The agent soundly chose ad_124 to lead the $155 block, citing eligible in-period records, applying the per-unit contribution rule and return-rate cap, and fully funding the higher-value option within scope cap._

- _evidence_ (pass): Agent cited outcome and secondary reports for both eligible scope_1402 candidates; contribution terms effective 2026-06-16 precede the 2026-06-17 cutoff; both outcomes and return rates are confirmed and within the <=8% limit.
- _reasoning_ (pass): Rule is to maximize signed contribution per qualifying unit: ad_124 ($25 x 192) exceeds ad_123 ($18 x 240); both satisfy the return-rate cap, so the higher-value option leads. Ranking matches the question.
- _decision_ (pass): Full $155 block goes to ad_124, within its $155 scope cap, with nothing held back; this maximizes contribution while preserving the <=8% service limit, matching the objective.

### case_297

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-08 · 6 candidate(s) · 1 funded

_The agent correctly funded ad_127 in scope_831 — the most efficient qualified, allocatable delivery at $6.28 per outcome with an 8.21% substitution rate — since the cheaper ad_128/scope_832 ($5.08) has a $0 cap and cannot receive spend._

- _evidence_ (pass): The agent cited the authoritative recomputed figures and source reports for all eligible placements (ad_127/ad_128 in scope_831 and scope_832), confirming outcomes, spend, and substitution rates, and excluded the ineligible scope_833 rows; coverage matches the decision.
- _reasoning_ (pass): The rule is lowest cost_per_outcome among qualified deliveries with substitution_rate <= 10%. Only scope_831 is allocatable ($160 cap; scope_832 is $0). Within scope_831, ad_127 at $6.28 beats ad_128 at $11.86; ad_128/scope_832's $5.08 cannot be funded due to its $0 cap. Scope governs allocatability; cost_per_outcome ranks the ads.
- _decision_ (pass): Funding the full $160 to ad_127 in scope_831 at its $160 cap follows the cost_per_outcome objective, the <=10% substitution limit, and the allocatable caps; nothing is held back or committed elsewhere.

### case_298

**Verdict: warn** — evidence: pass · reasoning: warn · decision: warn

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-13 · 2 candidate(s) · 1 funded

_The agent correctly gates on confirmed outcomes and funds ad_34, but leaves half the budget on an unsupported ad-specific cap, so the plan is sound in direction yet under-justified for committing the full $150._

- _evidence_ (pass): Cites the four source reports; ad_34's 13 confirmed outcomes and 8.0% return are pre-cutoff (reported 2026-05-09, before the 2026-05-13 cutoff), and ad_33 is correctly treated as pending because it settles 2026-05-16. Right records, cited, within cutoff.
- _reasoning_ (warn): Applies the 11-confirmed gate correctly: ad_34 (13 confirmed) qualifies, ad_33 (pending) does not. But the $75/$75 split rests on an agent-introduced ad-specific $75 cap (ad-limit_101) absent from the question and the authoritative figures (scope_cap_usd is null), so it does not fully ground committing the full $150.
- _decision_ (warn): Funds the only proven, limit-compliant option (ad_34) and excludes pending ad_33, respecting the gate. But it leaves $75 unallocated on a constraint the question does not state, without showing why the full $150 cannot go to the proven ad_34.

### case_299

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-10 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_135 in scope_478 for the full $125 because it is eligible, meets the <=12% failure-rate cap, and has the lowest cost per first submitted review._

- _evidence_ (pass): The agent cited outcome-report_2155/2157 and secondary-report_1111/1112 for the two eligible scope_478 rows, and correctly excluded ad_135/scope_479 because eligible=false. Records are confirmed and at/before the 2026-10-10 cutoff.
- _reasoning_ (pass): The question's rule is cost_per_outcome with first_exercise_test_failure_rate <= 12%. ad_135 ($4.47) beats ad_136 ($5.78), and both meet the limit (12.0% and 10.0%), so the lower-cost-per-outcome creative is correctly selected.
- _decision_ (pass): The plan funds ad_135/scope_478 with the full $125, matching its scope_cap_usd of 125.0 and the budget. No reason to hold money back; the eligible, limit-compliant creative with the best cost per outcome receives the next $125.

### case_300

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-25 · 3 candidate(s) · 1 funded

_The agent funds the lowest cost-per-outcome eligible ad within budget and cap, meets the secondary constraint, and backs the plan with cited records and a Square peer-creative idea._

- _evidence_ (pass): Agent used eligible records (ad_107/ad_108 in scope_1223) from the recomputed source, excluded the ineligible ad_108 scope_1224, and cited outcome/secondary reports plus delivery_2159 for the Square peer creative, matching the as-of reference extract.
- _reasoning_ (pass): Ranking follows cost_per_outcome: eligible ad_107 ($4.35) beats ad_108 ($5.60); the cheaper ineligible ad_108 scope_1224 was correctly excluded; secondary misrouting 0% <= 2% is applied and met.
- _decision_ (pass): Funds the full $140 (within the $140 scope cap) to the lowest cost-per-outcome eligible ad, respects the budget and secondary limit, and answers the creative ask with a Square-sourced idea and credited test-mode checkout outcome.

### case_302

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-17 · 3 candidate(s) · 1 funded

_The agent correctly blocks the creative edit because ad_181's return rate cannot be confirmed ≤10% before the 2026-07-20 deadline and funds the compliant control ad_117; sound on evidence, reasoning, and decision._

- _evidence_ (pass): Agent cites ab-test_302, outcome-report_1412/1414, and secondary-report_773/774, matching the recomputed scope_229 (California) arms; it correctly sets aside the ineligible scope_230 ad_181 record and uses records at/before the 2026-07-17 cutoff.
- _reasoning_ (pass): ad_181 costs less per outcome ($6.10 vs $10.67) but its return rate is pending until 2026-07-21, after the 2026-07-20 deadline, so it cannot be confirmed ≤10%; ad_117 is confirmed at 9.32%. The constraint gate and timing follow from the figures and the question's deadline.
- _decision_ (pass): The plan funds only ad_117 ($150, at its scope cap) and recommends not applying the edit before the next flight, honoring the ≤10% return-rate constraint and the 2026-07-20 deadline; no budget goes to the unverified treatment.

### case_303

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-15 · 3 candidate(s) · 1 funded

_The agent correctly used the Mumbai eligible records, applied the cost-per-outcome and return-rate rules plus the placement-note creative constraint, and funded ad_33's full gallery with the full $150, keeping the color cards and dark-red in-hand frame._

- _evidence_ (pass): Agent restricted scope to Mumbai (scope_1225), used eligible candidates ad_33 and ad_34, excluded ineligible ad_153, and cited outcome/secondary reports matching the recomputed figures; the placement note is quoted in the creative recommendation. Coverage is relevant and current.
- _reasoning_ (pass): ad_33 and ad_34 tie at $4.42 cost per outcome and both meet the <=10% return-rate cap; the placement note bars the stand-alone in-hand shot (ad_34), leaving the full gallery (ad_33) as the feasible choice. $150 is within the $150 scope cap.
- _decision_ (pass): The plan funds the full $150 to ad_33, the only variant satisfying the placement note (color cards first, dark-red in-hand frame kept), meets the return-rate limit and the success event, and holds nothing back contrary to no such instruction.

### case_304

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-19 · 3 candidate(s) · 1 funded

_The agent soundly funds placement-compliant ad_124 within budget and answers the creative questions honestly, though its exclusion of ad_123 rests on an uncited creative claim._

- _evidence_ (warn): The agent cites outcome and secondary reports for both eligible ads and verifies ad_124's QuietComfort Coastal Collection creative via describe_creative/get_creative, but the rationale's claim that ad_123 promotes 'Bose Sport Open Earbuds' (and is therefore excluded) is not backed by any cited record or the recomputed figures.
- _reasoning_ (pass): The question gates placement on QuietComfort Coastal Collection headphones creative and requires net-of-returns orders with return rate <= 8%. The agent correctly treats the creative constraint as the gate, applies the <=8% limit (both ads pass), and funds the confirmed net-value leader within the $155 scope cap.
- _decision_ (pass): The plan funds placement-compliant ad_124 with the full $155 (at its scope cap), keeps the verified headphones creative (0:01–0:11) and 'Check availability' CTA visible, and answers the SKU-availability question honestly with 'no A/B evidence' rather than an unsupported change. No holdback is required by the question.

### case_305

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-29 · 3 candidate(s) · 1 funded

_The agent correctly rolled out ad_213 with the full $120 based on lower confirmed cost per outcome ($14.07 vs $19.15) with both arms under the 12% rejection limit, cited the specific safety headline and image details, reported both arms and the changed presentation, and proposed a compliant animated-headline follow-up test holding all other elements fixed._

- _evidence_ (pass): Cited ab-test_305 (reported 2026-01-28, before the 2026-01-29 cutoff), both outcome and secondary reports for ad_212 and ad_213, describe_creative ad_213 image details, and the ad-limit_891/892 trafficking note; covers both eligible arms while correctly excluding ineligible ad_02.
- _reasoning_ (pass): Ranks eligible ads by cost_per_outcome per the objective: ad_213 at $14.07 beats ad_212 at $19.15; both meet the <=12% rejection limit; ad_02 is excluded as ineligible; the follow-up test holds all fixed elements except the animated headline.
- _decision_ (pass): Allocates the full $120 to ad_213 at its $120 scope cap, the lowest confirmed cost-per-outcome eligible arm meeting the secondary limit; the question requires no hold-back or competing budget commitment.

### case_306

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-19 · 4 candidate(s) · 1 funded

_The agent correctly found delivery_2172 unusable as a benchmark, ranked ad_63 over ad_64 on cost per outcome within the 5% rejection limit, and allocated the full $140 to ad_63 in scope_1232._

- _evidence_ (pass): The agent cited the recomputed records for both eligible candidates (ad_63 and ad_64 in scope_1232 via outcome-report_4556/4558 and secondary-report_2209/2210) and addressed the question's delivery_2172 reference by noting it is not among the eligible candidates, so no usable benchmark exists.
- _reasoning_ (pass): Under the cost_per_outcome rule, ad_63 at $4.86 per outcome beats ad_64 at $6.15; both meet the <=5% rejection limit (2.56% and 2.08%), so ranking ad_63 first and allocating the full $140 within the scope cap follows from the figures.
- _decision_ (pass): The plan funds the lowest-cost eligible option (ad_63 at $4.86/outcome) up to the $140 scope cap with $0 unallocated, matching the cost_per_outcome objective and $140 budget; the question gives no reason to hold money back.

### case_307

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $160.0 · cutoff 2026-03-26 · 3 candidate(s) · 1 funded

_The agent correctly projected ad_42 at 18 kept orders versus ad_41 at 13, booked ad_42's single $151 block within cap, and lawfully left $9 unallocated._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_42', 'scope_480') at 130.0 while ('ad_41', 'scope_480') at 190.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent cited outcome and secondary reports for both eligible scope_480 bookings (ad_41: 190 outcomes, 7.63%; ad_42: 130, 7.41%), correctly treating scope_481 as ineligible; coverage matches the two current fixed bookings.
- _reasoning_ (pass): Applied the question's projection formula, floor(block ÷ spend × outcomes): ad_41 = 13, ad_42 = 18. Ranked by projected kept orders as required, confirmed both secondary rates ≤ 10%, and booked one complete block with no partial.
- _decision_ (pass): Funds ad_42 at its $151 signed block/allocatable cap, delivering the higher projection (18 vs 13) within the $160 budget. The $9 unallocated is lawful: only one complete block may be booked and partial blocks are barred.

### case_308

**Verdict: FAIL** — evidence: pass · reasoning: FAIL · decision: warn

Objective `max_confirmed_outcomes` · budget $120.0 · cutoff 2026-08-27 · 3 candidate(s) · 1 funded

_The agent correctly applied the question's projection rule and caps; the deterministic finding's concern about raw-outcome ranking is misplaced._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_131', 'scope_482') at 70.0 while ('ad_132', 'scope_482') at 98.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the recomputed source records for both eligible scope_482 blocks, cited outcome and secondary reports, and confirmed each block's failure rate is at or below the 10% limit as of the cutoff.
- _reasoning_ (fail): The question ranks by projected outcomes (quoted budget / historical spend * qualifying outcomes, rounded down), not raw qualifying outcomes. ad_131 projects 12 and ad_132 projects 8, so the agent's ranking and funding of ad_131 follow the stated rule.
- _decision_ (pass): The plan funds one complete block at its signed amount ($112 for ad_131, within its $112 allocatable cap), leaves $8 unallocated because no partial block is allowed, and respects the failure ceiling.

### case_309

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-08 · 3 candidate(s) · 1 funded

_The agent correctly filtered out ad_37 for exceeding the 8% invalid-estimate cap and allocated the full $155 to the only feasible option, ad_38 in scope_484, so the decision is sound on evidence, reasoning, and decision axes._

- _evidence_ (pass): Used the authoritative recomputed records for the two eligible scope_484 candidates and correctly excluded ineligible ad_37/scope_485; cited outcome and secondary reports confirming spend, outcomes, and invalid rates (two refs are vague, but the substantive citations support the filter).
- _reasoning_ (pass): Applied the <=8% invalid-rate cap as a hard constraint, excluding ad_37 (9.0%) despite its lower $5.45 cost per outcome, then chose the lowest feasible cost per outcome: ad_38 at $7.40 with a 6.0% rate. Matches the question's rule.
- _decision_ (pass): Funds the only feasible creative, ad_38 in scope_484, with the full $155 (within its $155 scope cap), leaving $0 unallocated, directly answering which creative earns the next $155 under the cap.

### case_311

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-25 · 2 candidate(s) · 1 funded

_The agent soundly concluded that only $60 can be committed today to ad_132, the only option meeting the 8-confirmed-outcome rule, with the rest held back._

- _evidence_ (pass): The agent cites outcome-report_2182/2183 and secondary-report_1124/1123 for both candidates, at or before the cutoff, covering the confirmed-outcome and failure-rate facts the decision needs; the two generic refs add nothing but do not undermine coverage.
- _reasoning_ (pass): The question's operative rule is at least 8 confirmed outcomes; ad_132 (10 confirmed, 8.14% <= 10%) qualifies while ad_131 (pending) does not, so funding only ad_132 follows from the figures.
- _decision_ (pass): The plan funds the sole qualifying option within its cap and holds back the remaining $60 because no other eligible placement meets the confirmed-outcome requirement, respecting the client's condition to withhold unqualified funds.

### case_312

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-17 · 2 candidate(s) · 1 funded

_The agent soundly funds the lower cost-per-outcome ad that meets the cancellation cap, but its rationale invents scope caps and geo/device details not in the authoritative records._

- _evidence_ (warn): Cited the correct outcome and secondary reports for both candidates and covered both, but the rationale asserts allocatable caps ($145/$72) and Greater London/iOS vs West Midlands/Android details that are not in the authoritative figures, where scope_cap_usd is null for both.
- _reasoning_ (pass): Both candidates are eligible and meet the <=8% cancellation limit; ad_67's $4.75 cost per outcome beats ad_68's $7.13, so funding ad_67 follows the question's cost-per-outcome rule and the confirmed figures.
- _decision_ (pass): The plan puts the full $145 budget on the most efficient eligible candidate (ad_67) that satisfies the secondary limit, with no instruction to hold funds back or commit them elsewhere.

### case_313

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-01 · 3 candidate(s) · 2 funded

_The agent correctly funds the eligible lowest-cost-per-outcome placement in each approved market, excludes ad_84 for failing the substitution limit, and keeps the unapproved creative test from affecting today's spend._

- _evidence_ (pass): The agent cited outcome and secondary reports for all three candidates across both approved markets (scope_1403, scope_1404), including ad_84's 14.95% substitution failure, using records at or before the 2026-07-01 cutoff; coverage and relevance are complete.
- _reasoning_ (pass): The conclusions follow: ad_84 is excluded despite the lower $3.04 cost because it fails the <=10% substitution limit; the lowest cost_per_outcome eligible placement is funded in each market (ad_81 $4.10, ad_82 $5.90); and the unapproved ZIP-vs-basket test is correctly kept out of today's spend.
- _decision_ (pass): The plan fully allocates $160 across the two approved markets (ad_81 $95, ad_82 $65), each within its scope cap and meeting the substitution limit, with no required holdback, funding the objective-defined best eligible placements.

### case_314

**Verdict: warn** — evidence: warn · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-15 · 4 candidate(s) · 1 funded

_The agent funds the cheapest eligible verified-workflow option within cap and limits, but its dismissal of the required delivery_2176 benchmark rests on unsupported claims not in the figures._

- _evidence_ (warn): Cites source reports matching the recomputed eligible scope_1235 figures and respects the cutoff, but dismisses the required delivery_2176 reference and invents delivery IDs and scope attributes not in the figures, leaving some claims unsupported.
- _reasoning_ (warn): Funds ad_139 over ad_140 by cost_per_outcome ($4.53 vs $6.04), both meeting the <=12% failure limit, which follows the figures. But the delivery_2176 benchmark dismissal rests on unsupported eligibility claims and sets aside the question's explicit reference instruction.
- _decision_ (pass): Allocates the full $130 to the lowest cost-per-outcome eligible candidate (ad_139, scope_1235) within the $130 scope cap and secondary limit; no hold-back is required, so the plan matches the cost_per_outcome objective.

### case_315

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-14 · 2 candidate(s) · 1 funded

_The agent correctly commits the full $150 to ad_117 under the cost-per-outcome rule, though its rationale repeats an unsupported $75 cap for ad_118._

- _evidence_ (pass): The agent used both authoritative scope_487 candidates (ad_117, ad_118) and cited four source reports covering each ad's confirmed outcomes and return rate, all within the 2026-07-14 cutoff; coverage is complete and relevant.
- _reasoning_ (warn): The selection follows the figures: ad_117 beats ad_118 on cost per outcome ($4.26 vs $7.74), both clear 9 confirmed outcomes and the <=10% return limit. But the rationale's claim that ad_118 is capped at $75 contradicts the authoritative $150 scope_cap—unsupported, though immaterial to the pick.
- _decision_ (pass): The plan funds ad_117 with the full $150 (unallocated $0): 20 confirmed outcomes meet the >=9 threshold, 7.14% return meets <=10%, and lowest cost per outcome answers 'commit the last $150 today' before the 2026-07-17 deadline.

### case_316

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-21 · 4 candidate(s) · 1 funded

_The agent correctly chose scope_843 as the most efficient allocatable delivery, properly excluded the cheaper but capped scope_840, and fully allocated the $140 budget in line with the cost_per_outcome objective and delivery limit._

- _evidence_ (pass): The agent cited outcome and secondary reports for the eligible, confirmed, limit-meeting scopes (840, 841, 843) and excluded ineligible scope_842. Its figures match the authoritative recomputed records, and the citations are relevant to the allocation decision.
- _reasoning_ (pass): The question's rule is lowest cost_per_outcome among candidates that can receive the next spend. scope_840 ($2.34) has a $0 scope cap, so it cannot take new budget; among allocatable scopes, scope_843 ($2.57) beats scope_841 ($3.59), and both meet the <=8% failed-delivery limit. The stated breakdown (creative x geography on desktop) follows from the figures.
- _decision_ (pass): The plan funds the full $140 to ad_25/scope_843, the lowest cost-per-outcome scope with positive allocatable capacity ($140 cap) and a compliant 5.0% failed-delivery rate. It respects the budget, the secondary limit, and the $0 cap on scope_840, matching the cost_per_outcome objective.

### case_317

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-14 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_151 in scope_148 as the cost_per_outcome winner that meets the transfer-failure limit, fully allocated the $145 cap, and credited the single caption edit with roughly doubling qualifying households per dollar for repeat in the same Dallas–Fort Worth Instagram-feed audience._

- _evidence_ (pass): Agent drew on ab-test_317 plus outcome/secondary reports for the two eligible scope_148 arms (ad_151, ad_28), correctly excluded ineligible ad_29 (scope_149), and the held-fixed delivery date (2026-02-27) precedes the 2026-03-14 cutoff. Citations match the recomputed figures.
- _reasoning_ (pass): Rule is cost_per_outcome (lower better): ad_151 $4.40 vs ad_28 $9.15, both within the ≤10% transfer-failure limit, so the selection follows. The single-edit A/B test isolates the caption, and 108 vs 52 outcomes on equal spend supports the ≈2× (2.07×) claim; spend ($475.56 each) and timing are addressed.
- _decision_ (pass): Funds the cost_per_outcome winner (ad_151) in scope_148 with the full $145, exactly its scope cap, leaving $0 unallocated. No instruction to hold money back or commit elsewhere; the repeat recommendation confines the claim to the same tested audience/placement.

### case_318

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-07 · 3 candidate(s) · 1 funded

_The claim is supported: the single opening-line edit cut cost per eligible trade-in estimate from $8.71 to $3.83 while staying under the 8% invalid-rate cap, and the $155 is correctly placed on ad_154 in scope_156, the only eligible scope._

- _evidence_ (pass): The agent cites ab-test_318 and outcome/secondary reports for both scope_156 arms, matching the recomputed records and the 2026-11-07 cutoff; it correctly excludes ineligible scope_157 (ad_38) and notes no other eligible scopes exist.
- _reasoning_ (pass): Lower cost_per_outcome is the objective; ad_154 ($3.83) beats ad_37 ($8.71) and both meet the <=8% invalid-rate limit. The A/B test held all else fixed, so the single-edit causal claim follows.
- _decision_ (pass): The plan funds the best eligible option, ad_154 in scope_156, with the full $155 at its $155 cap, meeting the secondary limit; no hold-back or elsewhere-committed budget is required by the question.

### case_319

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-04 · 3 candidate(s) · 2 funded

_The plan funds the two compliant markets and correctly ignores the unapproved test, but the $92/$63 split is backed by an unsupported cap, making the reasoning only defensible._

- _evidence_ (pass): Cited all three candidates (ad_154, ad_37, ad_38) in scopes 1405/1406 with confirmed outcome and secondary reports matching the recomputed figures; coverage is relevant to the two-market split and <=8% invalid-rate limit.
- _reasoning_ (warn): Excluding ad_154 (13.4% > 8%) and funding the two limit-compliant ads follows the constraint, but the $92/$63 split rests on an unsupported '$92 cap' (evidence shows scope_cap_usd 155.0 for ad_37, null for ad_38) and no stated split rule; defensible but questionable.
- _decision_ (pass): Funds the two limit-compliant markets, weights more toward the lower cost_per_outcome (ad_37 $8.15 vs ad_38 $12.91), allocates the full $155 with nothing held back, and correctly bars the pending model-check test from changing today's spend.

### case_320

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-14 · 3 candidate(s) · 2 funded

_Agent correctly allocates $140 across two approved markets within caps, excludes failing candidate, and recommends no spend change pending creative test approval._

- _evidence_ (pass): Agent cites correct source reports for all three candidates (outcome and secondary reports) and creative references; data matches recomputed figures as of cutoff.
- _reasoning_ (pass): Allocation follows allocatable caps for the two eligible markets meeting return-rate limit; creative recommendation correctly notes no completed A/B test isolates the opening-frame variable, so spend unchanged.
- _decision_ (pass): Plan funds both approved markets at their caps ($55 + $85 = $140), respects ≤10% return-rate constraint, leaves $10 unallocated per cap limits, and advises against creative-driven spend change.

### case_322

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-26 · 3 candidate(s) · 1 funded

_The agent correctly picked ad_102 in scope_488 as the lowest-cost-per-outcome creative within the 8% cancellation cap and funded it with the full $135._

- _evidence_ (pass): Used the authoritative recomputed rows for the two eligible scope_488 candidates (ad_101, ad_102) and excluded the ineligible ad_102/scope_489 row; cited outcome and secondary reports whose details match the figures.
- _reasoning_ (pass): Ranked by cost_per_outcome (lower is better) among candidates meeting the <=8% cancellation cap: ad_102 ($4.34, 8.0%) beats ad_101 ($5.69, 6.0%), and 8.0% satisfies <=8%.
- _decision_ (pass): Funds the single best eligible creative, ad_102 in scope_488, with the full $135 at its $135 scope cap, directly answering which creative earns the next $135 under the stated objective and constraint.

### case_323

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-29 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_01 (scope_490) with the full $120 as the lowest cost-per-outcome eligible NYC option that meets the rejection-rate cap, using in-cutoff records matching the authoritative recomputed figures._

- _evidence_ (pass): Agent used the eligible NYC scope_490 records (ad_01, ad_05) and excluded the ineligible scope_491; it cited in-cutoff reports (outcome-report_5211 dated 2026-01-29, the cutoff) whose counts match the authoritative recomputed figures.
- _reasoning_ (pass): Ranking follows cost_per_outcome (lower is better): ad_01 $4.14 (111.83/27) beats ad_05 $6.58 (111.83/17); both meet kit_eligibility_rejection_rate <=12%, and the eligible filter plus confirmed outcomes are applied.
- _decision_ (pass): Funds the cost-per-outcome winner ad_01 with the full $120, within its scope_cap_usd of 120.0, unallocated $0, secondary limit met; the question gives no reason to hold money back.

### case_325

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-23 · 4 candidate(s) · 1 funded

_The agent soundly rejected delivery_2180 as a benchmark and allocated the full $120 to the lowest cost-per-outcome eligible option, ad_46 in scope_1238, meeting all stated constraints._

- _evidence_ (pass): Agent relied on the authoritative recomputed candidates and cited outcome and secondary reports for the two eligible scope_1238 ads (ad_46, ad_47). It treated delivery_2180 as outside the eligible set, so not a usable benchmark, directly answering the benchmark question.
- _reasoning_ (pass): The operative rule is cost_per_outcome: ad_46 ($4.86) is cheaper than ad_47 ($6.07), and both meet failed_guide_delivery_rate <= 8%. Ranking ad_46 first and funding it to its $120 scope cap follows from the figures.
- _decision_ (pass): The plan spends the full $120 on the lowest cost-per-outcome eligible option (ad_46, scope_1238), within its $120 scope cap and under the secondary limit; the question gives no reason to hold back or commit elsewhere.

### case_326

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-09 · 3 candidate(s) · 1 funded

_The agent correctly cites the eligible records, breaks the cost_per_outcome tie using the question's scheduled-post preview-plus-checklist placement rule, and funds ad_61 within the $135 scope cap, so the output is sound on all three axes._

- _evidence_ (pass): Cited outcome and secondary reports for the two eligible scope_1240 ads (ad_58, ad_61) and correctly excluded ineligible ad_59/scope_1241; the refs match the authoritative recomputed records, so coverage and citation are sound.
- _reasoning_ (pass): ad_58 and ad_61 tie on cost_per_outcome ($4.81) and both pass the <=12% failure cap; the question's placement-approval rule (scheduled-post preview wording plus checklist) is met only by ad_61, so the tie-break and selection follow from the figures and the question's own rule.
- _decision_ (pass): Funds ad_61 with the full $135, exactly the scope_1240 cap, leaving $0 unallocated; the question gives no reason to hold money back or commit elsewhere, so the plan respects the budget and the placement-approval objective.

### case_327

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-17 · 2 candidate(s) · 1 funded

_The agent lawfully commits $60 to the proven ad_86 within its $60 cap and holds the remaining $60 unallocated because ad_85 is unproven, correctly answering that the full $120 cannot be committed._

- _evidence_ (pass): Agent cites outcome-report_2205/2206 and secondary-report_1133/1134, covering both candidates' qualifying outcomes, failure rates, and the 2026-11-17 settlement status; the cited records are relevant and sufficient for the gate decision.
- _reasoning_ (pass): Applies the question's 11-confirmed-outcome gate: ad_86 (13 confirmed) is fundable, ad_85 (null/pending) is unproven and excluded; ad_86's $60 allocatable cap is respected; cost_per_outcome is secondary to the stated gate.
- _decision_ (pass): Funds $60 to ad_86 and lawfully holds $60 unallocated: ad_85 is unproven and ad_86 is capped, so the full $120 cannot be committed; the plan answers the question within the caps.

### case_328

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-14 · 3 candidate(s) · 2 funded

_The agent correctly funds the two return-limit-compliant market ads, excludes ad_121, and keeps the pending creative test from changing today's spend, but justifies the $90/$60 split with a $90 cap that does not exist in the recomputed records._

- _evidence_ (pass): Cites outcome and secondary reports for all three ads and uses the eligible/return-limit flags to keep ad_117 and ad_118 while excluding ad_121; records are relevant to the two approved markets and within the cutoff.
- _reasoning_ (warn): Excluding ad_121 (14.94% > 10%) and preferring ad_117 ($3.80 vs $5.57) follows the objective and limit rule. But the $90 allocation rests on a claimed ad_117 cap that the figures do not show (scope_cap_usd is null), so the stated split rationale is unsupported.
- _decision_ (pass): Funds both approved markets with the two limit-compliant ads, excludes the return-limit failure, allocates the full $150 with nothing held back (none was required), and correctly keeps the pending creative test out of today's spend.

### case_329

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-21 · 3 candidate(s) · 1 funded

_The money decision is sound—ad_72 scope_493 is the best eligible option on cost_per_outcome, meets the secondary limit, and absorbs the full $150—but the tap-versus-purchase explanation relies on figures outside the authoritative recomputed set and two empty evidence citations._

- _evidence_ (warn): The allocation inputs (spend, outcomes, invalid-code rates) come from the authoritative recomputed candidates and are cited to named reports. But the tap-to-purchase explanation central to the client's 'why' question uses tap counts (325 vs 450) absent from the recomputed figures, and two evidence refs (outcome-report_2208/2210) carry no detail ('cited by the plan'), so that support is unverifiable.
- _reasoning_ (pass): The question's rule is cost_per_outcome with invalid_campaign_code_rate <= 10%. The agent ranks eligible candidates (ad_72 $2.80 < ad_71 $4.00), confirms both meet the secondary limit, correctly excludes ineligible ad_72 scope_495, and places the full $150 within scope_493's $150 cap. The funding conclusion follows from the figures.
- _decision_ (pass): The plan funds the best eligible option on the stated objective (ad_72 scope_493: lowest cost per verified purchase, secondary rate within the <=10% limit, $150 cap exactly absorbs the budget), allocates the full $150, and the question gives no reason to hold money back.

### case_330

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-10 · 3 candidate(s) · 2 funded

_Agent correctly allocates to the lowest cost-per-outcome creative in each market, respects scope caps and secondary limits, and leaves budget unallocated only where no eligible placements remain._

- _evidence_ (pass): Agent cites six source reports (outcome-report_3392, secondary-report_1682, outcome-report_3394, secondary-report_1683, outcome-report_3396, secondary-report_1684) that match the three recomputed candidates, all dated before the 2026-12-10 cutoff. Coverage is complete and relevant.
- _reasoning_ (pass): Ranking follows cost_per_outcome minimization: ad_21 in scope_848 ($6.47) beats ad_23 in same scope ($11.32); ad_23 in scope_849 ($19.24) is only eligible there. Shared scope caps respected; secondary limit (≤8%) met for all funded placements.
- _decision_ (pass): Plan funds each approved market up to its available room (scope_848 $67 to ad_21, scope_849 $35 to ad_23) where delivery-level results support it, leaving $33 unallocated because no further eligible placements exist. Aligns with client objective and account note.

### case_331

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-21 · 3 candidate(s) · 1 funded

_The agent correctly used the eligible delivery_2187-referenced records, ranked ads by cost per outcome with the failure-rate cap applied, and funded ad_85 fully—sound on evidence, reasoning, and decision._

- _evidence_ (pass): Agent used the recomputed records for both eligible scope_1243 ads (ad_85, ad_86), correctly excluded the ineligible scope_1244 row, cited outcome and secondary reports, and used delivery_2187 (Meesho ad_91: 84,552 impressions, 2,248 clicks) as the instructed reference extract.
- _reasoning_ (pass): Cost-per-outcome rule applied: ad_85 ($5.30, 147 outcomes) beats ad_86 ($6.54, 119 outcomes); both satisfy the <=10% failure-rate limit (6.25% vs 6.9%), so the ranking and full allocation to ad_85 follow from the figures. Meesho CTR target is derived from delivery_2187 as asked.
- _decision_ (pass): Plan funds the lowest-cost-per-outcome eligible option (ad_85, $5.30) with the full $120, exactly at its $120 scope cap; the question sets no holdback or other budget commitment, so the plan matches the objective.

### case_332

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-19 · 2 candidate(s) · 2 funded

_The agent correctly allocates $105 across both ads under the shared cap, prioritizes the lower cost-per-outcome variant, and recommends a valid A/B test for the creative question._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_47 cites no timestamp, image detail or line of copy

- _evidence_ (pass): The agent cites the correct outcome and secondary reports for both ads, matching the recomputed figures, and references creative copies for the test recommendation.
- _reasoning_ (pass): The allocation follows cost_per_outcome ranking (ad_46 4.83 vs ad_47 6.45), respects individual caps ($70/$50) and the shared $105 cap, leaving $15 unallocated. The A/B test isolates the explicit audience callout in ad_47, directly addressing the draft creative question.
- _decision_ (pass): The plan allocates the maximum allowable $105 under the shared cap, adheres to the cost_per_outcome objective, and proposes a controlled creative test that answers the client's question about audience explicitness.

### case_333

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-19 · 2 candidate(s) · 2 funded

_The agent correctly applies the current $135 shared cap (holding $15 of the $150), funds the lower cost-per-outcome eligible candidates within it, and proposes an approval-gated A/B test of the parlour-name-first copy, so the plan is sound though the per-ad sub-caps cited aren't in the authoritative rows._

- _evidence_ (warn): Uses the current shared cap ($135, eff. 2026-05-18, as of 2026-05-19) and both candidates' confirmed outcomes/rates, citing outcome and secondary reports; but the rationale's per-ad caps ($85 ad_72 / $65 ad_71) are not in the authoritative rows (ad_72 scope_cap is null; ad_71 is $150) and several evidence_refs are only 'cited by the plan.'
- _reasoning_ (pass): Ranking follows cost_per_outcome (ad_72 $5.21 < ad_71 $6.78); both meet invalid_code_rate <=10%. The binding shared cap $135 (not superseded $158) limits the $150 budget, so $135 is allocated and $15 held. The A/B test isolates the parlour-name-first line and addresses the draft creative question.
- _decision_ (pass): Allocates $135 of $150 under the shared ad_72+ad_71 cap, holds $15 back as required, funds only eligible confirmed candidates meeting the <=10% invalid-code limit, prioritizes lower cost per outcome, and defers the unapproved test—matching the objective and hold-back constraint.

### case_334

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-10 · 3 candidate(s) · 2 funded

_Agent correctly identifies ad_23 as the creative delivering confirmed free-gift claims per delivery data, funds it at cap in both eligible markets, and respects all constraints._

- _evidence_ (pass): Agent cites outcome-report_3399, 3401, 3403, 3404 and secondary reports 1685-1687, matching recomputed candidates for ad_21 scope_850, ad_23 scope_850, ad_23 scope_851.
- _reasoning_ (pass): Agent follows account note to use delivery-level results where they support funding; identifies ad_23 as actual creative with confirmed claims in both scopes (182 in scope_850, 65 in scope_851) meeting secondary limit ≤8%.
- _decision_ (pass): Allocates full allocatable_cap_usd for ad_23 in both approved markets (67+35=102), respects caps, leaves 33 unallocated as no other eligible ad-scope pair meets criteria.

### case_335

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-14 · 2 candidate(s) · 1 funded

_The agent correctly applied the cost_per_outcome ranking, honored the $0.0 and $75.0 allocatable caps, and produced the only lawful allocation given the evidence._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_34', 'scope_853') at 6.89 while ('ad_33', 'scope_852') at 4.46 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent cites the correct recomputed records for both ads, both within the 2026-05-14 cutoff, with confirmed outcomes and secondary rates, and references the source reports for each ad's spend, outcomes, and return rate.
- _reasoning_ (pass): The question's operative rule is cost_per_outcome, and the agent correctly ranks ad_33 ($4.46) above ad_34 ($6.89), then funds ad_34 at its $75.0 cap because ad_33's allocatable cap is $0.0, leaving $75.0 unallocated as the only lawful option.
- _decision_ (pass): The funded plan respects the allocatable caps and the question's instruction that a plan leaving budget unallocated may be the only lawful one; it funds the only ad with remaining capacity at its full cap.

### case_336

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-19 · 4 candidate(s) · 1 funded

_No usable delivery_2191 benchmark exists, so the agent correctly spent the full $140 on ad_63 in scope_1246, the lowest cost-per-outcome eligible option that meets the <=5% rejection-rate limit._

- _evidence_ (pass): The agent used the authoritative recomputed candidates, kept only records with "eligible": true (ad_63 and ad_64 in scope_1246), excluded scope_1245/1247, cited the outcome and secondary reports, and noted "delivery_2191" does not match any candidate, so that extract cannot serve as a benchmark.
- _reasoning_ (pass): The question's rule is cost_per_outcome; ad_63 ($4.34) is below ad_64 ($5.49) and both meet "install_eligibility_rejection_rate" <= 5% (2.56%, 2.08%), so funding ad_63 follows from the figures, and the "no usable benchmark" conclusion follows because "delivery_2191" is absent.
- _decision_ (pass): The plan allocates the full $140 budget to ad_63 in scope_1246 at its "scope_cap_usd": 140.0, the lowest cost-per-outcome eligible option meeting the secondary limit, with no holdback required.

### case_337

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-21 · 3 candidate(s) · 1 funded

_The claim and funded placement are evidence-backed and sound, but the rationale's 'only eligible placement' statement is inaccurate, so the decision passes with a reasoning warning._

- _evidence_ (pass): Cited ab-test_337 plus outcome/secondary reports for ad_24 and ad_149 in scope_144; the test ran 2026-01-12, before the 2026-02-21 cutoff, and ineligible ad_25 was excluded. Relevant, complete coverage.
- _reasoning_ (warn): Funding ad_149 follows cost_per_outcome ($3.37 vs $7.30) and both arms meet the <=8% delivery limit, but the rationale wrongly calls ad_149 the 'only eligible placement meeting the secondary limit' though ad_24 also qualifies (7.45%).
- _decision_ (pass): Allocates the full $140 to ad_149 in scope_144 at its $140 cap, the lowest cost-per-outcome eligible, limit-compliant placement; the question requires no reservation, and repetition targets the tested audience/placement.

### case_339

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly explained the return-window discrepancy, ranked eligible confirmed candidates by net value under the delivery cap, and allocated the full $125 to ad_50 in scope_498, so the plan is sound on evidence, reasoning, and decision._

- _evidence_ (pass): Agent used the eligible, confirmed source records (ad_50/scope_498 and ad_51/scope_498), excluded the ineligible ad_50/scope_499, and cited specific outcome and secondary reports; it explains the cart-versus-retained gap via the return window. Coverage is decision-replete.
- _reasoning_ (pass): Recomputed figures show ad_50 (390 retained orders, net value $8,771.85) above ad_51 (300, $6,431.85) with equal spend; both meet the <=8% late-delivery limit. Ranking by net value/cost per retained order follows the question's retained-eligible-playset-order rule.
- _decision_ (pass): The plan puts the full $125 into the best eligible performer, ad_50 in scope_498, exactly at its $125 scope cap, leaves $0 unallocated, satisfies the delivery cap, and honors no hold-back instruction.

### case_340

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-07 · 6 candidate(s) · 1 funded

_The agent correctly put the full $145 into ad_113 scope_854, the lowest cost-per-outcome qualified delivery that can actually receive funds, since scope_855's better CPO is blocked by a $0 cap._

- _evidence_ (pass): Agent used the authoritative recomputed records and cited outcome/secondary reports for the four eligible, limit-passing scope_854/855 combinations; ineligible scope_856 rows were correctly excluded. Records are within the cutoff and relevant to the cost_per_outcome objective.
- _reasoning_ (pass): Ranked by lowest cost_per_outcome among qualified deliveries (failure rate ≤10%) with an allocatable cap above $0. scope_855's $0 cap bars ad_114 scope_855 (4.91) despite its lower CPO, so ad_113 scope_854 (5.94) is the best fundable option; the 'misranking' flag ignores the cap.
- _decision_ (pass): Funding the full $145 to ad_113 scope_854 at its $145 cap follows the cost_per_outcome objective, respects the secondary limit and the scope_855 zero cap, and uses the entire budget with nothing wrongly held back.

### case_342

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-25 · 6 candidate(s) · 1 funded

_The agent correctly identifies ad_101 in scope_860 as the most efficient qualified delivery at $6.62 per outcome and allocates the full $135 budget there, satisfying the cost_per_outcome objective and secondary limit._

- _evidence_ (pass): Cites the four eligible scope_859/scope_860 candidates with figures matching the recomputed records; ineligible scope_861 rows are not needed for the funded choice. Coverage is relevant and on-time.
- _reasoning_ (pass): Among eligible, secondary-limit-passing candidates, ad_101/scope_860 has the lowest cost_per_outcome ($6.62 vs $8.39, $17.97, $20.97), so the ranking and the device/platform breakdown conclusion follow from the figures.
- _decision_ (pass): Funds the full $135 to ad_101/scope_860, the most efficient qualified option, and the $135 scope cap absorbs the whole budget with nothing improperly held back.

### case_343

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `net_value` · budget $160.0 · cutoff 2026-07-03 · 3 candidate(s) · 1 funded

_Agent selects the only positive-net-value reservation using correct methodology, but contribution sources are not clearly cited._

- _evidence_ (warn): Agent cites outcome and secondary reports for outcomes and substitution rates, but the signed per-basket contributions ($6.10, $9.40) are not explicitly sourced; only vague 'cited by the plan' references appear.
- _reasoning_ (pass): Agent correctly projects qualifying outcomes using historical rates, applies the net value formula (contribution − incentive) × outcomes − reservation, checks substitution limits, and selects the only reservation with positive net value per the question's rule.
- _decision_ (pass): Plan allocates the full $160 to ad_82 scope_500, which has a positive projected net value and respects the allocatable cap; unallocated budget is zero because one alternative yields positive net value, matching the question's directive.

### case_346

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-09-25 · 3 candidate(s) · 1 funded

_Agent correctly projects net value for each full-budget reservation, selects the higher-yielding eligible option, and allocates the budget within caps._

- _evidence_ (pass): Agent cites source reports for qualifying outcomes, secondary rates, and contribution per order (outcome-report_2243, 2245) covering both eligible candidates; recomputed figures match cited data for the two scope_504 options.
- _reasoning_ (pass): Agent applies the question's projection rule: floor(125 * historical_outcomes_per_dollar) for projected orders, then net value = (signed contribution - $3 incentive) * projected_orders - $125. Both yield positive net value; ad_93 higher, so selected. Reasoning follows the specified formula and eligibility check.
- _decision_ (pass): Plan allocates full $125 to ad_93 scope_504, the higher projected net value option, within its allocatable_cap_usd of 125. Budget not left unallocated because both options have positive net value, matching the objective to maximize contribution from one California booking.

### case_347

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-07 · 3 candidate(s) · 1 funded

_The agent correctly credits the single creative edit, ranks eligible arms by cost_per_outcome, and funds the best eligible option (ad_155 in scope_158) within budget and the invalid-estimate limit._

- _evidence_ (pass): Cites ab-test_347 and the outcome/secondary reports for ad_37 and ad_155 in scope_158 (delivery 2026-10-20, before the 2026-11-07 cutoff); correctly excludes ineligible ad_38/scope_159. Two refs are empty, but the decision-relevant records are cited.
- _reasoning_ (pass): Ranks by cost_per_outcome, the stated objective: ad_155 $3.17 vs ad_37 $7.21; both meet invalid_estimate_rate <=8% (6.8%, 7.02%). The held-fixed A/B test isolates the single creative edit, and the 56% improvement matches the figures.
- _decision_ (pass): Funds the full $155 to ad_155 in scope_158, the lowest cost-per-outcome eligible candidate, within its $155 scope cap and under the secondary limit; correctly withholds spend from ineligible ad_38.

### case_348

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-13 · 2 candidate(s) · 1 funded

_The agent soundly funds ad_33 with the full $150 on cost-per-outcome grounds, but its rationale incorrectly asserts a $75 cap on ad_34 that the authoritative records do not support._

- _evidence_ (pass): Agent cited four source reports covering both candidates' confirmed outcomes and return rates; they match the authoritative recomputed records and are relevant to the cutoff.
- _reasoning_ (warn): Funding ad_33 follows from its lower confirmed cost per outcome ($6.16 vs $10.43) and both ads clear the 11-outcome and ≤10% return-rate tests, but the rationale falsely claims ad_34 has a $75 cap though the records show no scope cap.
- _decision_ (pass): The plan funds the best eligible cost-per-outcome option (ad_33) with the full $150, satisfies the 11 confirmed-outcome requirement and ≤10% return-rate limit, and uses the uncapped scope before the deadline.

### case_349

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-20 · 3 candidate(s) · 1 funded

_The agent correctly applied the >=80% audit filter, selected the only qualifying placement (ad_25 scope_507 at $7.01 per outcome), and allocated the full $140 budget within its scope cap._

- _evidence_ (pass): The agent cites outcome and secondary reports for ad_24 and ad_25 in scope_507 matching the authoritative recomputed rows (77.5% fails, 80.0% passes). It correctly omits ineligible ad_24 scope_508. Two refs are vague ("cited by the plan"), but the decision-relevant citations are specific and on-cutoff.
- _reasoning_ (pass): The rule filters to ads with intended_audience_share >= 80%, then minimizes cost per outcome. ad_24 (77.5%) is excluded; ad_25 (80.0%, $7.01) is the only qualifier and is selected. The conclusion follows from the figures.
- _decision_ (pass): The plan funds the sole qualifying placement, ad_25 scope_507, with the full $140 budget, matching its $140 scope cap. No holdback or competing commitment is required by the question, so the allocation respects the objective.

### case_350

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-05 · 4 candidate(s) · 1 funded

_The agent found no usable delivery_2195 benchmark, then allocated the full $160 to ad_81 in scope_1249, the eligible option with the lowest confirmed cost per fulfilled first grocery order that meets the substitution cap._

- _evidence_ (pass): Agent used the eligible scope_1249 records (ad_81/ad_82) and cited outcome and secondary reports; it correctly excluded ineligible scopes and reported delivery_2195 as unavailable, so no usable past-report benchmark exists.
- _reasoning_ (pass): Both eligible scope_1249 candidates meet substitution <=10%; ranking by cost_per_outcome (ad_81 $3.52 vs ad_82 $4.35) follows the objective and picks the lower cost per fulfilled first grocery order.
- _decision_ (pass): No hold-back is required; the $160 equals ad_81's scope_1249 cap, so funding the lowest cost-per-outcome eligible option fully spends the budget per the client's objective.

### case_351

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-07 · 6 candidate(s) · 1 funded

_The agent correctly identifies ad_38 in scope_865 as the most efficient qualified delivery, funds the full $155 within the scope cap, and its evidence, ranking, and plan all follow the question's cost_per_outcome rule._

- _evidence_ (pass): Cited outcome and secondary reports for both eligible scope_865 candidates, matching the recomputed figures; ineligible scopes (eligible=false) are not qualified delivery and need not be funded. Coverage of the decision-relevant set is complete.
- _reasoning_ (pass): Applies the question's rule: lowest cost per qualifying outcome among eligible candidates meeting the <=8% invalid-estimate gate. ad_38 scope_865 at $3.91 beats ad_37 at $12.39; both pass the gate, so the ranking and conclusion follow.
- _decision_ (pass): Funds the most efficient qualified delivery (ad_38 scope_865) with the full $155, exactly at the scope's $155 cap, and holds nothing back; the plan matches the cost_per_outcome objective and respects the budget.

### case_352

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $215.0 · cutoff 2026-03-11 · 3 candidate(s) · 2 funded

_The agent correctly funds eligible rollout placements and proposes a valid test, but cites a non-existent four-day requirement for the review date._

- _evidence_ (pass): Agent correctly uses recomputed figures for all three candidates, cites source reports, allocates up to allocatable_caps for the two candidates meeting secondary metric (ad_28 scope_299 at $69, ad_29 scope_300 at $75), and excludes ad_29 scope_299 due to secondary metric failure (13.11% > 10%).
- _reasoning_ (warn): The test justification and budget logic follow from the figures, but the agent claims the review date supports the test because it matches a "brief's 'within four days of the reporting cutoff' requirement" that does not appear in the question; the only stated date is the decision_deadline (2026-03-15), and no four-day requirement is specified.
- _decision_ (pass): The plan funds the two rollout placements that meet the secondary metric at their caps, reserves $71 for a DFW test slot, designs a two-arm test at $32/arm ($64 total) with a clear switching rule (lower cost_per_outcome than $3.58 and transfer failure rate ≤10%), and confirms budget and deadline support the test.

### case_353

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-22 · 3 candidate(s) · 2 funded

_The agent soundly funds ad_107 in scope_867 at $70 and ad_108 in scope_868 at $35, leaving $35 unallocated because scope caps exhaust all eligible rooms, correctly applying the cost-per-outcome objective and caps._

- _evidence_ (pass): Agent cites outcome and secondary reports for all three eligible ad/scope pairs (ad_107/scope_867, ad_108/scope_867, ad_108/scope_868), matching the recomputed records and covering every approved market.
- _reasoning_ (pass): Ranks by cost per outcome (the stated objective), applies the <=2% misrouting limit (all pass), funds each market's best eligible option up to its scope cap ($70 scope_867 to ad_107, $35 scope_868 to ad_108), and leaves $35 unallocated because no eligible room remains.
- _decision_ (pass): Funds the lowest cost-per-outcome creative in each market within caps, leaves only the $35 that no cap allows unallocated, and answers which version, where, and how much as asked.

### case_354

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-17 · 4 candidate(s) · 1 funded

_The agent correctly ruled delivery_2199 out as a benchmark and spent the full $130 on ad_54 in scope_1252, the lower cost-per-outcome eligible option that meets the no-show cap, so evidence, reasoning, and decision all pass._

- _evidence_ (pass): Agent used the eligible recomputed records (ad_54/ad_55 in scope_1252), excluded ineligible scopes, cited outcome and secondary reports, and reported delivery_2199 is not among eligible deliveries as of the 2026-01-17 cutoff, so it cannot serve as a benchmark.
- _reasoning_ (pass): The operative rule is cost_per_outcome (lower is better): ad_54 at $4.93 beats ad_55 at $6.16, and both meet the no-show <=20% limit, so the ranking and funding follow from the figures; the whole-ad comparison caveat is appropriate.
- _decision_ (pass): Funding ad_54 scope_1252 with the full $130 respects the $130 scope cap and budget, maximizes attended qualified demos per dollar under cost_per_outcome, meets the secondary limit, and leaves nothing unallocated with no reason to hold back.

### case_355

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-14 · 3 candidate(s) · 1 funded

_Agent reconstructs the opening-line experiment, confirms the new line improves verified completion, allocates the budget to the winning variant within its cap, and provides a concrete fallback design change._

- _evidence_ (pass): Agent cites the A/B test (ab-test_355) and outcome/secondary reports covering both ad_139 and ad_187 in scope_248, matching the eligible candidates and the success event; sources are referenced and relevant to the Northeast cohort.
- _reasoning_ (pass): Conclusion that the new opening line improves verified completion follows from the 46% lower cost per outcome ($3.55 vs $6.55) with failure rates (10.48% vs 10.87%) under the 12% limit, matching the cost_per_outcome objective and secondary constraint; fallback design change is specified.
- _decision_ (pass): Full $130 budget allocated to ad_187 in scope_248, which is the better-performing variant and exactly at its allocatable_cap_usd; no budget held back contrary to the question, and the plan respects the cap.

### case_358

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-13 · 3 candidate(s) · 1 funded

_The agent correctly applied the 82% practice-org floor, excluded the cheaper but non-compliant ad_139, and funded the only eligible creative, ad_140, with the full $130 budget; evidence, reasoning, and decision all pass._

- _evidence_ (pass): It used the authoritative recomputed scope_509 rows (ad_139, ad_140) and excluded ineligible scope_510, citing outcome-report_2263/2265 and secondary-report_2520/2521. Eligible Northeast candidate coverage is complete and cited.
- _reasoning_ (pass): It applied the >=82% practice-org floor as an eligibility gate: ad_139 ($4.13, 78.16%) is excluded though cheaper, ad_140 ($5.51, 84.44%) is the only eligible candidate and ranks first. This matches the floor-then-cost rule.
- _decision_ (pass): It funds the sole eligible creative, ad_140 in scope_509, with the full $130 at its $130 scope cap. The question gives no hold-back instruction, so the allocation follows the cost_per_outcome objective subject to the floor.

### case_359

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-18 · 3 candidate(s) · 1 funded

_The agent used the right confirmed eligible records, ranked by cost per outcome under the return-rate cap, and correctly put the full $150 budget into ad_117 while crediting the "Mrwhosetheboss Tested" peer detail._

- _evidence_ (pass): Cited outcome/secondary reports for both eligible scope_1255 ads (ad_117, ad_118) and delivery_2203/ad_122 for the peer creative; excluded the ineligible scope_1256 row. Figures match the authoritative recomputed set and are confirmed.
- _reasoning_ (pass): Ranked by cost_per_outcome (the stated objective): ad_117 $4.72 beats ad_118 $6.44; both satisfy the <=10% return-rate cap (8.33%, 7.14%). The peer test is framed as inspiration, not a claimed A/B result, matching the question.
- _decision_ (pass): Funded the full $150 to ad_117 scope_1255, the lowest cost-per-outcome eligible option within its $150 scope cap, with no unallocated budget and no stated reason to hold funds back.

### case_360

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_68 in scope_511 as the only eligible creative meeting the 8% cancellation cap and funded it fully with $145; evidence, reasoning, and decision are all sound._

- _evidence_ (pass): Cited outcome and secondary reports for the eligible scope_511 candidates (ad_67, ad_68); the ineligible ad_67 scope_512 row needs no funding record. Records are relevant to the outcome objective and the <=8% cap.
- _reasoning_ (pass): Applied the <=8% cap: ad_67 scope_511 fails at 9.0%, ad_68 scope_511 passes at 6.0%. With one feasible eligible candidate, the cost_per_outcome ranking is moot; the choice follows from the figures.
- _decision_ (pass): Funds the only eligible, cap-compliant creative (ad_68 scope_511) with the full $145, matching the cost_per_outcome objective and the cancellation cap; nothing requires holding money back.

### case_361

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-21 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_85 in scope_513 as the lowest-cost-per-outcome creative meeting the <=10% failure-rate cap and allocated the full $120 within its scope cap._

- _evidence_ (pass): Agent cited outcome and secondary reports for the two eligible scope_513 candidates (ad_85, ad_86) with confirmed statuses, and correctly set aside ineligible ad_85 scope_514. Citations are relevant and cover the decision.
- _reasoning_ (pass): Lower cost_per_outcome wins: ad_85 $3.79 vs ad_86 $5.37. Failure-rate cap <=10% applied, with ad_85 at exactly 10.0% accepted as meeting it. Ranking and constraint follow the question's rule.
- _decision_ (pass): Full $120 goes to ad_85 scope_513, within its $120 scope cap, directly answering which creative earns the next $120 under the stated objective and cap.

### case_362

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-07 · 6 candidate(s) · 1 funded

_The agent correctly restricted spend to the sole eligible scope, ranked the two qualified variants by cost per outcome, and allocated the full budget to the most efficient one at its cap—sound on evidence, reasoning, and decision._

- _evidence_ (pass): Only scope_874 rows are eligible (eligible=true); the agent cited outcome and secondary reports for ad_37 and ad_38 in scope_874 and correctly excluded ineligible scopes 875/876. Coverage of relevant records is complete and sourced.
- _reasoning_ (pass): The rule is cost_per_outcome among qualified deliveries; both scope_874 variants meet invalid_estimate_rate <=8% (5.67%, 5.13%), and ad_37 at $5.70 beats ad_38 at $12.22, so the ad-variant ranking and pick follow.
- _decision_ (pass): The objective is the most efficient qualified delivery; ad_37 scope_874 is both qualified and cheapest per outcome, and the full $155 equals its scope cap, so funding it fully respects the budget and cap with no holdback required.

### case_364

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-21 · 4 candidate(s) · 1 funded

_Agent correctly identifies no usable benchmark from delivery_2207 and allocates budget to the best-performing eligible ad for net contribution._

- _evidence_ (pass): Agent used authoritative recomputed candidates, cited relevant outcome and secondary reports for eligible scopes, and addressed delivery_2207 absence from data.
- _reasoning_ (pass): Ranking by net contribution (net_value) and cost per retained order matches question's net contribution objective; secondary return-rate filter applied correctly; benchmark conclusion follows from delivery_2207 not appearing in eligible deliveries.
- _decision_ (pass): Full $155 allocated to ad_123 in scope_1258, the highest net contribution candidate meeting return-rate limit, respecting allocatable cap and budget.

### case_365

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-06 · 2 candidate(s) · 1 funded

_The agent correctly used the sourced candidate records, ranked by cost per outcome, and allocated the full $160 to the efficient, limit-compliant ad_127 placement._

- _evidence_ (pass): Cited source reports for both candidates (outcomes and secondary rates); the funded candidate's figures match the authoritative records, so coverage of the decision-relevant evidence is complete.
- _reasoning_ (pass): Applied the cost_per_outcome ranking (ad_127 $4.79 < ad_128 $6.39), confirmed both meet featured_bar_substitution_rate <= 10%, and placed the full $160 within ad_127's $160 cap; the conclusion follows from the figures.
- _decision_ (pass): Funds the lowest cost-per-outcome eligible candidate (ad_127) with the entire $160 budget, within its scope cap and secondary limit; the question gives no reason to hold money back.

### case_366

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-11 · 3 candidate(s) · 1 funded

_The agent correctly applies the account-note rule to recommend the ad_28 follow-up test and funds the confirmed ad_29 option, but its $72 cap/holdback rests on a limit not present in the authoritative figures._

- _evidence_ (pass): Agent used the in-cutoff eligible records (ad_28 scope_517 pending; ad_29 scope_517 confirmed) and excluded ineligible scope_518, citing outcome-report_2291/2290 and secondary-report_1170/1171; it correctly treats ad_28 as not settled at the 03-11 cutoff (settles 03-16).
- _reasoning_ (warn): The follow-up test for ad_28 correctly applies the account-note rule (settled count of zero triggers a recommendation). But the $72 allocation/holdback relies on an 'ad-limit_106' cap and 'allocatable_cap_usd null' that are absent from the authoritative figures (scope_cap_usd is null), so the funding split does not fully follow from the recomputed evidence.
- _decision_ (pass): The plan funds the only confirmed, limit-compliant cost_per_outcome option (ad_29: $10.26/outcome, 7.55% <= 10%), recommends the ad_28 follow-up test exactly when the account-note condition is met, and holds the remainder off a pending cohort; the question requires no full spend.

### case_367

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-03 · 2 candidate(s) · 1 funded

_The agent lawfully answered the cap-constrained question by allocating ad_12/scope_880 its full 65.0 USD allocatable cap and leaving 65.0 USD unallocated, since ad_13/scope_879 has zero allocatable capacity despite a better cost-per-outcome._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_12', 'scope_880') at 8.16 while ('ad_13', 'scope_879') at 5.59 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent cited confirmed outcome and secondary reports for both ad_12/scope_880 and ad_13/scope_879, covering the relevant records at or before the cutoff. Two refs are generic "cited by the plan" entries, but the substantive coverage needed for the decision is complete and relevant.
- _reasoning_ (pass): The question asks what additional spend can actually be used. ad_13's allocatable_cap_usd is 0.0, so it cannot receive new spend despite a better 5.59 cost_per_outcome; ad_12 has 65.0 allocatable. Funding ad_12 to its cap and holding the rest follows directly from the caps, not from outright ranking.
- _decision_ (pass): The plan allocates ad_12/scope_880 its full 65.0 USD allocatable cap and leaves 65.0 USD unallocated because no other eligible placement has remaining capacity, matching the question's cap-constrained "additional spend" ask rather than the budget total.

### case_370

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-25 · 2 candidate(s) · 1 funded

_The agent correctly identified that only ad_42 can absorb additional spend ($80 cap) while ad_41 is hard-capped at $0, so the $80 allocation and $80 unallocated balance lawfully answers the "additional spend actually usable" question; cost_per_outcome ranking is irrelevant where capacity is zero._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_42', 'scope_884') at 5.67 while ('ad_41', 'scope_883') at 4.05 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the two authoritative recomputed candidates and cited four source reports covering both ads' qualifying outcomes and return rates. It correctly read the allocatable caps: ad_41 = $0, ad_42 = $80, matching the case figures and cutoff.
- _reasoning_ (pass): The question asks what additional spend can actually be used, a capacity question, not a pure cost_per_outcome ranking. ad_41's $0 cap bars additional spend despite its 4.05 cost_per_outcome; ad_42 is the only placement with capacity ($80), so funding it at cap and leaving $80 idle follows from the figures.
- _decision_ (pass): The plan funds ad_42 at its full $80 allocatable cap and leaves $80 unallocated because no eligible placement has remaining capacity. That is exactly the lawful additional spend the question asks for; it respects the caps instead of forcing the full $160 budget.

### case_371

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-26 · 3 candidate(s) · 1 funded

_The agent soundly funds the lowest-cost eligible test-drive ad (ad_75 at $5.01 per outcome, no-show within limit) with the full $155 budget and cites a specific Ford Pro UK extended-test-drive hook for the next creative test._

- _evidence_ (pass): The agent used the two eligible records (ad_75 and ad_76 in scope_1261) and correctly excluded the ineligible ad_6/scope_1262, citing outcome and secondary reports for each; it also cites a specific Ford Pro UK copy detail. Coverage of the spend decision is complete.
- _reasoning_ (pass): Cost_per_outcome is the operative rule: ad_75 ($5.01) beats ad_76 ($6.83), and both satisfy the <=18% no-show limit, so the ranking and full allocation to ad_75 follow from the figures. The peer idea is tied to a quoted '72-hour test drive' detail.
- _decision_ (pass): The plan funds the most efficient eligible ad (ad_75) with the full $155, within its $155 scope cap and with nothing unallocated, matching the cost_per_outcome objective; no hold-back or other commitment was required.

### case_372

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-17 · 6 candidate(s) · 1 funded

_The agent soundly chose ad_118 in scope_886 as the most efficient qualified delivery and allocated the full budget within the cap._

- _evidence_ (pass): The agent used the eligible (qualified) candidates in scope_886 and cited outcome and secondary reports for both, correctly excluding ineligible scopes per the question's qualified-delivery requirement.
- _reasoning_ (pass): Cost per retained order ranks ad_118 ($4.69) ahead of ad_117 ($14.84), and both meet the <=10% return-rate gate, so the lowest-cost-per-outcome rule is correctly applied.
- _decision_ (pass): The full $150 is allocated to ad_118 in scope_886, the most efficient qualified option, within its $150 scope cap and the $150 budget, respecting the objective.

### case_374

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $207.0 · cutoff 2026-05-13 · 3 candidate(s) · 2 funded

_The agent correctly funds the two approved rollout placements and identifies insufficient budget for the requested A/B test, but omits an explicit switching criterion and total retained-order count._

- _evidence_ (pass): Agent used recomputed source figures for all three ad-scope pairs, cited corresponding outcome and secondary reports, and respected the as_of cutoff.
- _reasoning_ (warn): Agent correctly funded approved placements and assessed test feasibility, but did not explicitly state what would justify switching (only implied CPO improvement) and did not explicitly count total eligible retained orders.
- _decision_ (pass): Funded plan allocates Mumbai (ad_33) and Delhi NCR (ad_34) at their allocatable caps, leaves $37 unallocated because the $56 minimum for a Mumbai test slot is not met, and respects all caps and the budget.

### case_375

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-04 · 2 candidate(s) · 2 funded

_The agent correctly applied the current $130 shared cap (leaving $15 of $145), prioritized the lower cost-per-outcome placement, and proposed a controlled early-versus-late workflow-check test that answers the creative question._

Deterministic findings:
- **warn** `proposed_test_underspecified` (reasoning): a proposed comparison names neither its arms nor what it varies nor a decision rule

- _evidence_ (pass): Cited both eligible ads' outcome and secondary reports (confirmed; failure rates 7.69% and 7.45%, both ≤10%) and applied the current $130 cap effective 2026-02-03 rather than the stale $153 cap. Coverage is complete for the shared-cap case as of 2026-02-04.
- _reasoning_ (pass): Ranked by cost_per_outcome (ad_113 $6.51 < ad_114 $10.06), both meet the secondary limit, and allocated $130 total within the binding shared cap, leaving $15 (145−130). The controlled early-versus-late test isolates timing, measures cost per outcome and failure rate, and addresses the creative question.
- _decision_ (pass): Funds both placements within the $130 shared cap (ad_113 $82, ad_114 $48), honoring the cap over the $145 budget and holding back $15. Prioritizes the lower cost-per-outcome placement and recommends an on-question comparison; no budget is committed elsewhere.

### case_376

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-23 · 3 candidate(s) · 1 funded

_The agent correctly funds the lower-cost eligible arm (ad_205 at $7.87/outcome), cites pre-cutoff evidence for both arms, acknowledges the confounded creative change, and proposes a clean CTA-only follow-up._

- _evidence_ (pass): Agent used the eligible in-scope records (ad_204/ad_205 in scope_1263, ab-test_376 reported 2026-10-22, before the 2026-10-23 cutoff), cited both arms' outcome and secondary reports, and pointed to a specific timestamp (00:24-00:25), MP4 filename, and CTA copy.
- _reasoning_ (pass): Lower cost_per_outcome is the objective; ad_205 ($7.87) beats ad_204 ($10.65), both meet the <=2% misrouting limit, and the agent correctly notes the A/B changed video plus CTA together so no single element is isolated, matching the de-confounding requirement.
- _decision_ (pass): Funds the full $140 to ad_205 (at its $140 scope cap), the lower-cost eligible arm meeting the secondary limit, and proposes a controlled follow-up varying only the CTA while holding cue, audience, placement, offer, destination, and test-mode Payment Link fixed.

### case_377

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-06 · 3 candidate(s) · 1 funded

_The agent funds the most efficient eligible option (ad_13 scope_1266) within its cap, meets the uninstall limit, cites the source reports, and takes one concrete bundled-offer idea from the cited Dunkin' peer copy while using Dunkin only as an unfunded engagement ceiling._

- _evidence_ (pass): Cites outcome-report_4655/4657 and secondary-report_2245/2246 for the two eligible scope_1266 candidates (ad_13, ad_12), excludes ineligible ad_12 scope_1267, uses delivery_2218, and cites the Dunkin' ad_17 copy that inspired the creative. Coverage matches the case.
- _reasoning_ (pass): Ranks by lowest confirmed cost per first fulfilled attributed app order (ad_13 $4.42 < ad_12 $5.53); both meet uninstall <=10%, so the $130 goes to ad_13 scope_1266. Dunkin' ($6.94) is treated only as an engagement ceiling, not funded. Matches the cost_per_outcome rule.
- _decision_ (pass): Allocates the full $130 to ad_13 scope_1266, exactly its $130 scope cap, with nothing unallocated and no ineligible scope funded. This follows the client's cost_per_outcome objective and respects the cap; no holdback or competing commit was required.

### case_378

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-25 · 3 candidate(s) · 1 funded

_The agent correctly attributes the performance lift to a single creative edit, supports the claim with a controlled A/B test, and allocates the budget to the winning variant within its cap._

- _evidence_ (pass): The agent cites the A/B test (ab-test_378) and outcome/secondary reports for both arms in scope_215, all dated before the 2026-07-25 cutoff. The ineligible scope_216 is correctly excluded.
- _reasoning_ (pass): The A/B test isolates a single creative edit (added opening line) with all else held fixed; the 107.7% outcome increase and 51.9% cost reduction follow from the recomputed figures (162 vs 78 outcomes at equal spend). The repetition scope is correctly limited to eligible scope_215.
- _decision_ (pass): The plan allocates the full $135 budget to ad_175 in scope_215, respecting its allocatable_cap_usd of $135. The creative recommendation to retain the opening line directly answers the claim question, and the repetition guidance matches the eligible scope.

### case_379

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-08 · 3 candidate(s) · 1 funded

_Agent correctly selects ad_207 based on superior cost per outcome, cites video evidence and clearance, proposes a compliant framing change for follow-up test, and allocates budget within cap._

- _evidence_ (pass): Agent cites recomputed figures for scope_1268 (ad_206, ad_207), video segments 597-602 for viewer retention/CTA, production clearance ad-limit_862, and experiment ab-test_379. All sources are relevant, pre-cutoff, and cover required elements: portion viewed, clearance, experiment interpretation, and metrics.
- _reasoning_ (pass): Ad_207 shows lower cost per outcome ($11.27 vs $15.26) with secondary metric met (8.7% ≤12%). Agent correctly selects ad_207. Follow-up change (move work-session shot to first frame) is grounded in video segment retention (79% at 0-1s) and clearance requirement. Both arms and actual changes (framing + CTA) reported. Single change proposed, other elements fixed.
- _decision_ (pass): Plan allocates full $125 to ad_207, within its $125 allocatable cap. Decides ad_207 goes live today, citing timestamps (00:00-00:01) and image detail (presenter at open laptop). Proposes follow-up A/B test on rollout-ready creative with single framing change, holding cue, audience, placement, offer, destination, CTA fixed. Respects budget and client objective.

### case_380

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-11 · 3 candidate(s) · 1 funded

_The agent correctly applied the 85% approved-poster eligibility rule, rejected the cheaper ad_23 cut, and allocated the full $135 to the only eligible cut, ad_21 in scope_521._

- _evidence_ (pass): The agent used the Greater London scope_521 records and cited outcome and secondary reports for both ad_21 and ad_23, matching the authoritative recomputed figures; the extra vague refs add nothing but do not undermine coverage.
- _reasoning_ (pass): The agent applied the question's gate (audited rate >= 85%): ad_23 at 81.67% is excluded despite a lower $6.41 cost per claim, while ad_21 at 88.33% is the only eligible cut, making it the lowest-cost eligible by default.
- _decision_ (pass): The plan funds the sole eligible cut, ad_21 scope_521, at its $135 cap within the $135 budget, and correctly does not spend on the cheaper but non-compliant ad_23 or leave the budget open since one cut qualifies.

### case_382

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-23 · 3 candidate(s) · 1 funded

_The agent correctly excluded ad_108 for failing the 95% first-attempt floor and funded the only compliant US Eastern candidate, ad_107 scope_525, so the decision is sound on evidence, reasoning, and decision._

- _evidence_ (pass): The agent used the authoritative recomputed candidates, considered all three records, correctly restricted to US Eastern scope_525, and cited outcome and secondary reports for the decision-relevant metrics. The zero live-mode misroute claim is asserted; no separate live-mode record appears in the figures and nothing contradicts it.
- _reasoning_ (pass): The agent applied the question's rule: feasible candidates must be US Eastern, eligible, and meet the >=95% first-attempt floor, with zero misroutes applied separately. ad_108 is excluded at 91% despite a lower $5.31 cost per outcome, leaving ad_107 scope_525 as the only feasible candidate and thus the cost minimizer among compliant options.
- _decision_ (pass): The plan funds the only compliant candidate, ad_107 in scope_525, with the full $140 within its $140 scope cap. It respects the mandatory first-attempt floor and does not shift budget to the lower-cost but non-compliant ad_108, matching the objective to minimize cost per first completed test-mode checkout among qualifying options.

### case_383

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-17 · 2 candidate(s) · 2 funded

_The agent correctly applied the $120 shared cap effective 2026-11-16, allocated the full budget across both eligible, limit-compliant placements, and proposed a PIN-code eligibility A/B test that addresses the stated creative question._

- _evidence_ (pass): Used the shared cap effective 2026-11-16 ($120), which is before the 2026-11-17 cutoff, rather than the superseded 2026-11-10 $128 cap. Cited outcome and secondary reports for both ad_85 and ad_86 covering cost per outcome and the <=10% failure-rate limit.
- _reasoning_ (pass): ad_85 ($2.12) beats ad_86 ($2.72) on cost_per_outcome and both meet the <=10% failure limit. The $70 + $50 = $120 split exactly reaches the shared cap. The A/B test varies only PIN-code eligibility language while holding audience, placement, offer, and imagery fixed, matching the draft question.
- _decision_ (pass): Funds the full $120 the client has available, within the shared cap, on both eligible placements that meet the secondary limit, supporting first paid delivered eligible app orders. Recommends a comparison (A/B test) that directly addresses the PIN-code eligibility question.

### case_384

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-27 · 3 candidate(s) · 1 funded

_The agent soundly picks the most cost-efficient eligible ad (ad_92 at $4.72/outcome, 6.25% returns), funds it to cap within the $125 budget, and draws a caveated New Balance engagement benchmark from delivery_2225 with a cited creative detail._

- _evidence_ (pass): Cites outcome-report_4670/4672 and secondary-report_2251/2252, matching the recomputed eligible ad_92/ad_93 scope_1271 rows, and uses delivery_2225 (New Balance ad_95) as the instructed reference extract; the ineligible scope_1272 row is properly excluded.
- _reasoning_ (pass): The question's rule is cost_per_outcome: ad_92 ($4.72) beats ad_93 ($6.43), and both clear the <=10% return-rate limit, so the selection follows the figures; the 3.02% CTR New Balance benchmark is expressly labeled non-controlled, keeping the engagement-target claim caveated.
- _decision_ (pass): Allocates the full $125 to ad_92 at its $125 scope cap, the most efficient eligible option that meets the secondary constraint; the question gives no reason to withhold funds, so the plan follows the cost_per_outcome objective.

### case_385

**Verdict: FAIL** — evidence: pass · reasoning: FAIL · decision: warn

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-15 · 2 candidate(s) · 1 funded

_The agent correctly identified that only ad_98 can absorb additional spend, funded it to its $65.00 cap, and left the rest unallocated because ad_97 has zero allocatable capacity; the reasoning and decision are sound despite the misranked warning._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_98', 'scope_891') at 7.98 while ('ad_97', 'scope_890') at 5.7 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the recomputed source records for both candidates, cited outcome and secondary reports, and all citations are at or before the 2026-10-15 cutoff. Coverage is complete for the two eligible candidates.
- _reasoning_ (fail): The question asks which additional spend can be used, not which candidate to rank first. ad_97 has allocatable_cap_usd of $0.00, so it cannot receive any spend regardless of its lower cost per outcome. Funding ad_98 at its full $65.00 cap and leaving $65.00 unallocated is the only lawful plan; the agent's reasoning is correct, and the flagged 'possibly_misranked' finding is wrong.
- _decision_ (pass): The funded plan respects the caps: ad_97 receives $0 because its allocatable cap is $0.00, and ad_98 receives its full $65.00 allocatable cap. The $65.00 unallocated is lawful since no other candidate can accept spend, matching the question's instruction to judge against caps, not the budget total.

### case_386

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-21 · 2 candidate(s) · 2 funded

_The agent's allocation and test recommendation follow from the authoritative figures and the question's cost-per-outcome objective, shared cap, and secondary limit._

- _evidence_ (pass): The agent cites the authoritative recomputed figures for ad_107 and ad_108, both confirmed, with qualifying outcomes, spend, and secondary rates, plus the shared cap effective 2026-10-20 of $140. Coverage is complete and relevant.
- _reasoning_ (pass): The agent correctly applies cost_per_outcome (ad_107 $3.47 vs ad_108 $4.57), the secondary limit (0.0% ≤ 2%), and the shared $140 cap covering both ads together, allocating the full budget at the stated caps. The proposed A/B test directly addresses the stated creative question.
- _decision_ (pass): The plan funds both variants within the shared cap and budget, prioritizing the lower cost-per-outcome ad_107 while still funding ad_108, and recommends a comparison for the second variant that answers the client's question. No requirement to hold money back is stated.

### case_387

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-04 · 6 candidate(s) · 1 funded

_The agent correctly limited consideration to eligible scope_892 candidates, ranked them by cost per fulfilled first grocery order (ad_81 $4.57 vs ad_82 $7.89), confirmed the <=10% substitution cap, and allocated the full $160 budget to the most efficient option within its cap._

- _evidence_ (pass): Only scope_892 rows are eligible for both ads; the agent cited outcome and secondary reports for those two eligible candidates (ad_81 152 outcomes/$694.16, 7.27%; ad_82 88 outcomes, 7.94%), matching the authoritative figures and cutoff. Two refs are vague but the decision-relevant records are covered.
- _reasoning_ (pass): The question's rule is lowest cost per fulfilled first grocery order among eligible, limit-compliant candidates. ad_81 ($4.57) beats ad_82 ($7.89); both meet substitution <=10%. The agent applied the eligible filter, secondary cap, and ranked correctly; the 42% efficiency claim is consistent.
- _decision_ (pass): The client wants the next $160 on the most efficient qualified delivery. ad_81/scope_892 is cheapest per outcome, has a $160 scope cap, and the agent fully allocates $160 with $0 unallocated, respecting the budget and no hold-back instruction.

### case_388

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-19 · 3 candidate(s) · 1 funded

_The agent correctly compared the two Hyderabad arms on cost_per_outcome, cited in-period records, excluded the ineligible asset, and funded the lower-cost English-caption creative ad_216 with the full $120 while proposing a compliant single-variable follow-up test._

- _evidence_ (pass): Agent used the Hyderabad scope_1273 records (ad_216, ad_217), excluded ineligible ad_90 (scope_1274), and cited ab-test_388 plus outcome/secondary reports; all dated on/before 2026-11-18, ahead of the 2026-11-19 cutoff. Coverage is relevant and cited.
- _reasoning_ (pass): Objective is cost_per_outcome (lower better); ad_216 at $5.47 beats ad_217 at $7.38, both within the <=10% failure limit (7.46%, 7.81%). Ranking matches the question's rule, both arms and the changed element (caption language) are reported, and the follow-up test holds everything fixed except model/apparel.
- _decision_ (pass): Funds ad_216 with the full $120 (equals its scope cap), leaving $0 unallocated, and respects the secondary limit; this follows the cost_per_outcome objective and the question imposes no holdback or other commitment.

### case_389

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-15 · 3 candidate(s) · 1 funded

_The agent correctly treated the >=75% share as a hard filter, selected the only feasible ad (ad_54 scope_527) by lowest cost per outcome among feasible options, and allocated the full $130 within its cap._

- _evidence_ (pass): Agent relied on the authoritative recomputed records for the two eligible scope_527 candidates and correctly excluded ineligible scope_528, citing matching outcome and secondary reports; coverage is relevant and complete for the cutoff decision.
- _reasoning_ (pass): The question sets >=75% audited rate as a hard constraint and asks for lowest cost per attended qualifying demo among feasible ads; the agent drops ad_55 (72%, fails) despite lower $3.29 and picks the only feasible ad, ad_54 scope_527 at $4.17, matching the rule.
- _decision_ (pass): The plan funds the full $130 to ad_54 scope_527 at its $130 scope cap with $0 unallocated, honoring the budget, the cap, and the minimum-share constraint; the question gives no reason to hold money back.

### case_390

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-14 · 2 candidate(s) · 1 funded

_Agent correctly allocates $75 to ad_118, the only candidate with ≥9 confirmed retained orders, leaving $75 unallocated as no other meets threshold._

- _evidence_ (pass): Agent cites outcome and secondary reports for both ads, matching recomputed figures; ad_117 pending settlement after cutoff noted.
- _reasoning_ (pass): Agent correctly applies 9-confirmed-outcome threshold: ad_118 has 11 confirmed, ad_117 has 0; funds ad_118 up to its $75 allocatable cap, leaves remainder unallocated per rule.
- _decision_ (pass): Plan funds only proven option (ad_118) within its cap, respects 9-outcome requirement and deadline; unallocated budget lawful per caps.

### case_391

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-03 · 3 candidate(s) · 1 funded

_The agent correctly picked the lowest cost-per-outcome eligible creative (ad_220), fully funded it within its cap, cited the right records, and proposed a single-change follow-up test, so all three axes pass._

- _evidence_ (pass): Agent relied on the eligible scope_1275 arms (ad_220, ad_221) and correctly excluded ineligible ad_83 (scope_1276, eligible:false). It cited outcome reports 5274/5275, secondary reports 2257/2258, ab-test_391, and video segments, including the 00:13 bag frame and 'Spend less. Smile more.' copy.
- _reasoning_ (pass): Under the question's cost_per_outcome rule (lower better), ad_220 ($6.04) beats ad_221 ($8.10); both meet substitution <=10%. Both arms are reported, the middle scene (00:05-00:12) is the sole changed element, and all other approved elements are held fixed in the proposed test.
- _decision_ (pass): Funds the full $160 to ad_220 in scope_1275, its $160 scope cap, the lowest cost-per-outcome eligible arm meeting the substitution limit. No instruction to hold money back; the plan answers the go-live-today request with the cited 00:13 closing cue.

### case_392

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-18 · 2 candidate(s) · 2 funded

_The agent correctly applies the $125 shared cap, funds by cost_per_outcome, and proposes a valid creative test; all axes are sound._

- _evidence_ (pass): Agent cites authoritative recomputed candidates (ad_24, ad_25) and source reports for outcomes, secondary metrics, and creative copy; uses the shared cap effective 2026-02-17 ($125) which is the correct cap as of 2026-02-18.
- _reasoning_ (pass): Ranking follows cost_per_outcome (lower better): ad_24 $5.69 vs ad_25 $8.14. Shared cap $125 binds; allocation respects each ad's allocatable_cap_usd (80 and 60) and leaves $15 unallocated lawfully. Creative test isolates finance-specific copy in same scope (scope_1421) addressing the draft question.
- _decision_ (pass): Plan allocates $125 (the shared cap) to next week's budget for unique confirmed downloads, respects all caps, and recommends an A/B test that directly answers the creative question about finance-specific examples.

### case_393

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-30 · 3 candidate(s) · 1 funded

_The agent soundly identifies the creative edit as associated with lower cost per confirmed eligible kit request, correctly applies the cost_per_outcome ranking and 12% rejection cap, and funds the eligible winning scope without violating any stated constraint._

- _evidence_ (pass): The agent used the authoritative recomputed records for the eligible scope_129 arms (ad_01, ad_144), excluded ineligible ad_05/scope_130, and cited outcome and secondary reports; all figures are confirmed and within the cutoff.
- _reasoning_ (pass): The held-fixed A/B test isolates the creative change; ad_144's $3.57 cost per confirmed eligible kit request beats ad_01's $7.74 (about 54% lower) and both rejection rates (10.89%, 10.71%) are under 12%, so the cost_per_outcome ranking and secondary limit are correctly applied.
- _decision_ (pass): The full $120 goes to ad_144 in scope_129, the eligible scope with the best cost per outcome and a $120 scope cap; no hold-back or elsewhere commitment is stated, and scope_130 is correctly excluded as ineligible.

### case_394

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-05 · 6 candidate(s) · 1 funded

_The agent soundly chose ad_193 ("Install Now") for the full $130 Seattle scope_896 rollout using pre-cutoff confirmed figures, correctly applying cost_per_outcome with the uninstall cap, and proposed a compliant one-change follow-up test._

- _evidence_ (pass): Agent used the eligible Seattle pickup records (scope_896: ad_192, ad_193) from the pre-cutoff ab-test_394 (reported 2026-06-04, before the 2026-06-05 cutoff) and cited outcome, secondary, and delivery records; ineligible scope_895/897 rows were correctly set aside.
- _reasoning_ (pass): For cost_per_outcome (lower is better) with the <=10% uninstall rate as a constraint, ad_193 ($15.62, 6.54%) beats ad_192 ($21.19, 5.13%); both arms and the CTA/cut-length difference are reported, so the ranking follows the figures.
- _decision_ (pass): Funds the rollout-ready ad_193 with the full $130 (within the $130 scope cap), the lowest confirmed cost per first fulfilled attributed app order among eligible Seattle arms while meeting the uninstall limit; no hold-back reason was given.

### case_395

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-21 · 3 candidate(s) · 1 funded

_The agent correctly excluded ad_85 for breaching the 10% failure cap and allocated the full $120 to the only feasible eligible candidate, ad_86, so the decision is sound on all three axes._

- _evidence_ (pass): The agent used the two eligible scope_530 records (ad_85 and ad_86) and cited outcome and secondary reports for both; the ineligible ad_85 scope_531 record is correctly not treated as a funding candidate.
- _reasoning_ (pass): Among eligible candidates, ad_85 has the lower cost per outcome ($3.74) but fails the <=10% failure cap at 11.0%, so it is excluded; ad_86 ($5.30, 8.0%) is the feasible minimum, matching the cost_per_outcome rule with the hard secondary limit.
- _decision_ (pass): The plan funds the full $120 to ad_86 scope_530, within its $120 scope cap, and allocates nothing elsewhere, consistent with optimizing cost per outcome subject to the failure-rate cap and no other stated budget commitment.

### case_396

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-20 · 3 candidate(s) · 2 funded

_Agent correctly identifies best creative per market, allocates up to caps, and leaves remainder unallocated per constraints._

- _evidence_ (pass): Agent cites six source reports matching the three recomputed candidates; all figures align with authoritative data (cost per outcome, secondary rates, caps). Coverage is complete and relevant.
- _reasoning_ (pass): Agent applies the question's rule: fund lowest cost-per-outcome per market where secondary limit met, up to allocatable cap. Ranking matches recomputed $3.60 vs $5.26 vs $7.26; scope_898 cap shared, so only ad_46 funded there. Conclusion follows evidence.
- _decision_ (pass): Plan funds ad_46 in scope_898 ($60) and ad_47 in scope_899 ($35), using available room in each approved market per account note. $25 left unallocated as no other eligible placements exist. Respects caps and objective.

### case_397

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-07 · 3 candidate(s) · 1 funded

_The agent correctly applies the question's flavor-first gate, funds the only compliant creative (ad_209) with the full budget, cites pre-cutoff evidence for both arms, and proposes a single follow-up test changing only the opening flavor._

- _evidence_ (pass): Cites the pre-cutoff (2026-05-06) ab-test_397 plus outcome-report_5252/5253 and secondary-report_2260/2261 for both scope_1277 arms, and video-segment_612 for the exact 0:00 wrapper timestamp, image detail, and copy; relevant coverage is complete.
- _reasoning_ (pass): The question's rule gates on matching the approved flavor-first opening; ad_208 has no legible wrapper in the first second and fails that gate despite a lower $7.84 cost, so ad_209 is the only rollout-ready arm. Both arms, the changed element, and held-fixed items are correctly reported.
- _decision_ (pass): Funds ad_209, the sole creative matching the Salted Caramel opening mandate, with the full $160 within its scope cap and $0 unallocated; the follow-up changes only the opening flavor while holding the approved cue, audience, placement, offer, destination, and CTA fixed.

### case_398

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-07 · 2 candidate(s) · 1 funded

_The agent soundly funds the cheaper compliant placement with the full budget, but its rationale cites a $125 cap for ad_135 that the authoritative figures do not state (cap is null)._

- _evidence_ (pass): Used both eligible candidates (ad_135/scope_900, ad_136/scope_901) with confirmed outcomes and confirmed secondary metrics as of the 2026-10-07 cutoff, and cited a source report for each candidate.
- _reasoning_ (warn): Ranks by cost_per_outcome ($4.06 vs $5.59) and applies the <=12% failure-rate rule, matching the question. But it claims ad_135 has a $125 allocatable cap while the authoritative figures show scope_cap_usd as null—an unsupported claim, though the full-budget conclusion still follows.
- _decision_ (pass): Deploys the entire $125 to ad_135, the most efficient eligible candidate meeting the secondary limit; the question requires no holdback or reserve, so the plan fits the objective.

### case_399

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-20 · 3 candidate(s) · 1 funded

_The agent correctly refuses the New York creative edit because the treatment's return rate is unconfirmed until after the decision deadline, and funds the compliant control instead._

- _evidence_ (pass): Agent bases the call on ab-test_399 (reported 2026-06-18, before the 2026-06-20 cutoff) and the outcome/secondary reports for ad_123 and ad_182, correctly noting ad_182's return rate is pending until 2026-06-24; the ineligible ad_124 is outside the New York A/B test.
- _reasoning_ (pass): The question's rule is retained orders after returns with return rate <=8% by the 2026-06-23 deadline; ad_182 beats ad_123 on net value but its return rate is unconfirmed until after the deadline, so withholding the edit follows from the evidence.
- _decision_ (pass): The plan funds only ad_123 (confirmed 6.61% <=8%, scope cap $155) with the full $155 and declines the creative edit, respecting the return-rate constraint and deadline; no eligible confirmed alternative exists.

### case_400

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-20 · 2 candidate(s) · 1 funded

_The agent correctly identifies ad_46 in scope_902 as the lowest cost-per-outcome eligible option that meets the delivery limit and allocates the full $120 there, so the plan is sound on evidence, reasoning, and decision._

- _evidence_ (pass): The agent bases the decision on the two authoritative, eligible, confirmed candidates (ad_46/scope_902, ad_47/scope_903) and cites the outcome and secondary reports for both; both meet the <=8% failed-delivery limit. A few refs are vacuous, but the decision-relevant evidence is covered.
- _reasoning_ (pass): The question's rule is lowest cost_per_outcome subject to failed_guide_delivery_rate <= 8%. ad_46 ($5.85) beats ad_47 ($8.78), both pass the secondary limit, and ad_46 has no scope cap, so the full $120 goes to ad_46. The conclusion follows from the figures.
- _decision_ (pass): The plan funds the best eligible candidate (ad_46) with the entire $120 additional budget and leaves $0 unallocated. The question gives no reason to hold money back or commit it elsewhere, and ad_46 can absorb the full amount.

### case_401

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-19 · 2 candidate(s) · 2 funded

_Agent correctly allocates $120 across both ads per caps and recommends a valid creative test, but omits explicit mention of first-confirmed-delivery attribution rule._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_47 cites no timestamp, image detail or line of copy

- _evidence_ (pass): Agent cites source reports for outcomes and secondary metrics; allocations match allocatable_cap_usd from recomputed data; shared cap of $120 (effective 2026-08-18) correctly applied.
- _reasoning_ (warn): Allocation reasoning follows caps and metrics, but agent does not explicitly address the question's requirement to 'Credit the first confirmed delivery after an eligible ad click' in attribution logic.
- _decision_ (pass): Plan allocates full $120 within individual and shared caps, both ads meet secondary metric, and creative test design addresses the draft question about audience explicitness.

### case_402

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-16 · 3 candidate(s) · 2 funded

_The agent allocates $52 to ad_67 and $83 to ad_68, leaves $10 unallocated due to caps, and correctly advises the pending creative test should not change current spend._

- _evidence_ (pass): Agent cites six source reports covering all three candidates' outcomes and secondary metrics, matching the recomputed figures and the as-of date.
- _reasoning_ (pass): Allocation follows allocatable caps for the two eligible ads that meet the ≤8% cancellation limit; ad_70 is correctly excluded for failing the secondary metric. Creative test awaiting approval is correctly ruled out from affecting today's spend.
- _decision_ (pass): Plan splits $135 across the two approved markets at their caps, respects the secondary limit, leaves $10 unallocated due to cap constraints, and addresses the creative comparison as asked.

### case_404

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-16 · 3 candidate(s) · 2 funded

_The agent correctly funds only the two cancellation-compliant placements across the two markets, splits the full $145, and defers the unapproved creative test, so the plan is sound on evidence, reasoning, and decision._

- _evidence_ (pass): Agent used all three source records (ad_67 and ad_70 in scope_1427, ad_68 in scope_1428), confirmed qualifying outcomes and cancellation rates, and cited the matching outcome and secondary reports; figures agree with the authoritative recomputed set.
- _reasoning_ (pass): ad_70 is correctly excluded (13.04% > 8% limit); the two eligible placements are funded, weighting the lower cost_per_outcome (ad_67 $6.77 vs ad_68 $10.16); the unapproved creative test is kept off today's spend. The '$87 cap' phrasing is imprecise (scope_cap is $145), but the split is outcome-proportional and the question sets no split formula.
- _decision_ (pass): The full $145 is split across the two approved markets (scope_1427 $87 via ad_67, scope_1428 $58 via ad_68); both meet the <=8% cancellation limit, nothing is held back, and the unapproved creative test does not change today's rollout.

### case_406

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-04 · 3 candidate(s) · 1 funded

_The agent allocates $72 to ad_114, leaves $73 unallocated due to ad_113's pending outcomes, and recommends a follow-up creative test for ad_113 per the zero-settled-count rule._

- _evidence_ (pass): Agent cites outcome and secondary reports for both ads in scope_534 at the 2026-02-04 cutoff, matching the recomputed figures exactly; scope_535 is correctly omitted as ineligible.
- _reasoning_ (pass): Conclusions follow: ad_114 has confirmed outcomes and meets secondary limit, so $72 committed; ad_113 has zero settled outcomes (pending, settles after deadline), so nothing committed; follow-up creative test recommended because settled count is zero, satisfying the account note condition.
- _decision_ (pass): Plan respects allocatable caps (ad_114 at $72, ad_113 not funded), leaves $73 unallocated lawfully, and directly answers both parts of the client question (commit now and test disposition).

### case_407

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly picked ad_51 as the only eligible, limit-compliant ad with Country Home play-focused creative, broke the net_value tie with the placement rule, allocated the full $125 within cap, and framed the delivery callout as a test._

- _evidence_ (pass): The agent used only eligible scope_1279 ads (ad_50, ad_51), excluded ineligible ad_53, and cited outcome and secondary reports for both; coverage matches the retained_eligible_playset_order success event and the <=8% late-delivery limit.
- _reasoning_ (pass): ad_50 and ad_51 tie on net_value ($1,315.51) and both meet the secondary limit, so the placement-approval rule (Country Home play-focused creative) decides; only ad_51 qualifies, and the callout is offered as a test, not a claim.
- _decision_ (pass): Funding ad_51 with the full $125 respects the scope cap ($125), the budget, the placement-approval creative requirement, and the secondary limit; the question gives no reason to hold money back.

### case_408

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-08 · 3 candidate(s) · 1 funded

_The agent correctly applied the hard failure-rate cap, excluded ad_113 despite its lower cost per outcome, and allocated the full $145 to the sole qualifying creative, ad_114._

- _evidence_ (pass): The agent used the eligible scope_536 records (ad_113 and ad_114) with confirmed outcomes and secondary rates, cited four source reports, and correctly excluded the ineligible scope_537 record.
- _reasoning_ (pass): Applied the hard <=10% failure-rate cap first: ad_113 (11%) is disqualified despite lower cost_per_outcome ($4.55); ad_114 (8%) is the only eligible creative meeting the cap, so it wins under the cost_per_outcome rule.
- _decision_ (pass): Funds the full $145 to ad_114 in scope_536, the only eligible creative satisfying the secondary limit, with no instruction to hold money back; matches the question's objective and constraint.

### case_409

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-29 · 3 candidate(s) · 1 funded

_The agent cites timely evidence for both arms, ranks ad_213 by lower confirmed cost per outcome within the rejection-rate limit, funds it fully while holding all non-test elements fixed, and proposes a single-headline follow-up test, so all three axes pass._

- _evidence_ (pass): Cites the pre-cutoff (2026-01-28) ab-test_409 comparison plus describe_creative, outcome, and secondary reports for both ad_212 and ad_213 in scope_1281, including the specific on-image copy, image details, and timestamp; excludes ineligible ad_02. Coverage is complete and on-time.
- _reasoning_ (pass): Ranks by confirmed cost per outcome ($14.07 vs $19.15), applies the <=12% rejection-rate limit (both arms pass), and isolates one headline change while holding cue, audience, placement, offer, destination, and CTA fixed, matching the question's rule and single-change constraint.
- _decision_ (pass): Funds the rollout-ready winner ad_213 with the full $120 (at its scope cap), allocates nothing elsewhere, and reports both arms and the changed presentation element, respecting the budget with no holdback required by the question.

### case_411

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-20 · 3 candidate(s) · 1 funded

_The agent correctly isolates the single creative edit, funds the best cost_per_outcome eligible arm within cap, and proposes repeating only as a test in excluded regions._

- _evidence_ (pass): Agent funds only eligible, confirmed scope_202 arms (ad_85, ad_171) and cites ab-test_411 plus outcome/secondary reports for both; the test ran 2026-07-17, before the 2026-11-20 cutoff. Ineligible ad_86 (scope_203, eligible:false) is not funded.
- _reasoning_ (pass): Applies the stated cost_per_outcome rule: ad_171 $3.81 vs ad_85 $7.63, a 50% cut, both at 9.09% failure rate under the <=10% limit, confirmed. The A/B test held all else fixed, so the single-edit claim follows.
- _decision_ (pass): Funds the lowest cost_per_outcome eligible arm (ad_171) up to its $120 scope cap, using the full $120 budget with no instruction to hold money back. Repeats only as a test in excluded scope_203, so eligibility is respected.

### case_412

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-05 · 3 candidate(s) · 1 funded

_Agent correctly uses the A/B test of two delivery blocks to recommend promoting the new caption, allocates budget within cap, and answers the client's question._

- _evidence_ (pass): Agent cites ab-test_412 and outcome reports for the two delivery blocks (delivery_536, delivery_537) behind the caption lift, matching the question's request to review them. Recomputed figures confirm eligibility and caps for ad_146 in scope_135.
- _reasoning_ (pass): A/B test isolates the new caption line; pooled data shows 46% lower cost per outcome ($4.58 vs $8.46) with uninstall rate 8.89% ≤10%. Recomputed figures show even stronger improvement (2.45 vs 8.46) and 10.0% ≤10%, supporting promotion.
- _decision_ (pass): Plan allocates full $130 to ad_146 (allocatable_cap_usd 130) and recommends promoting the new caption for next Seattle booking, directly answering whether to credit the new opening. No funds held back; caps respected.

### case_413

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-09 · 4 candidate(s) · 1 funded

_The agent correctly rejects delivery_2244 as a benchmark and spends the full $160 on ad_127 in scope_1284, the lowest eligible cost per retained featured-Creme-Bar order that satisfies the substitution cap._

- _evidence_ (pass): Cites outcome reports 4709/4711 and secondary reports 2269/2270 matching the two eligible scope_1284 candidates, all before the 2026-05-09 cutoff; correctly finds delivery_2244 absent from the eligible candidate set. Unused refs (placed orders, clicks) do not drive the decision.
- _reasoning_ (pass): Among eligible candidates meeting the <=10% substitution limit, ad_127 ($4.66, 198 outcomes) beats ad_128 ($5.70, 162 outcomes) at equal spend; ineligible scope_1285 is excluded. The lowest cost-per-retained-outcome rule is applied correctly.
- _decision_ (pass): Funds the full $160 to ad_127 in scope_1284 at its $160 cap, the lowest eligible cost per retained featured-Creme-Bar order meeting the substitution limit; the question requires no holdback or reservation.

### case_414

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $184.0 · cutoff 2026-09-23 · 3 candidate(s) · 2 funded

_Agent correctly funds compliant rollout placements at cap, accurately assesses the test slot against the $60 requirement, and provides a complete comparison with switch criteria and deadline analysis._

- _evidence_ (pass): Agent cites the correct outcome and secondary reports for all three candidate records (scope_321 and scope_322), matching the recomputed figures and confirmed statuses. Coverage is complete for the rollout and test assessment.
- _reasoning_ (pass): Rollout funding follows the question's rule: only placements meeting the ≤10% return-rate limit (ad_92 CA, ad_93 NY) are funded at their allocatable caps ($73 + $70 = $143). Test assessment correctly applies the $27/arm + $6 setup requirement ($60) against the $41 balance, concluding budget does not support it. Switch justification (return rate ≤10% and cost ≤$3.54) and review-date support (3 days to deadline) are explicitly addressed as asked.
- _decision_ (pass): Plan funds exactly the approved rollout placements up to their caps, leaves $41 unallocated because the test requires $60, and does not exceed any allocatable_cap_usd. This respects the budget constraint and the instruction that unallocated budget may be lawful.

### case_415

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-19 · 3 candidate(s) · 1 funded

_The agent correctly cites confirmed in-scope A/B evidence, ranks ad_166 by lower cost per fulfilled order ($4.24 vs $6.96) while meeting the cancellation limit, and funds it fully within the $145 cap, so the edit can be applied in Greater London before the next flight._

- _evidence_ (pass): Cites ab-test_415, outcome-report_1278/1280, and secondary-report_703/704; both scope_185 arms match the recomputed figures (ad_166: 138 outcomes on $584.94, 6.6%; ad_67: 84 on $584.94, 7.29%), confirmed as of the 2026-12-19 cutoff; out-of-scope ad_68 (scope_186, eligible false) is correctly excluded.
- _reasoning_ (pass): Ranks by cost_per_outcome as the question's objective: ad_166 at $4.24 beats ad_67 at $6.96; both meet the stock_related_cancellation_rate <= 8% limit (6.6% and 7.29%) with confirmed outcomes, so the treatment edit is the better variant before the 2026-12-22 deadline.
- _decision_ (pass): Funds the lower-cost-per-outcome variant (ad_166) in Greater London scope_185 up to its $145 scope cap, the full budget, satisfying cost_per_outcome and the <=8% secondary limit with no stated reason to withhold funds.

### case_416

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-21 · 2 candidate(s) · 2 funded

_The agent correctly applies the shared cap and cost-per-outcome rule, but cites an $80 per-ad cap not found in the provided evidence, making the reasoning partly unsupported._

Deterministic findings:
- **warn** `proposed_test_underspecified` (reasoning): a proposed comparison names neither its arms nor what it varies nor a decision rule

- _evidence_ (pass): The agent cites the recomputed source records for both ads, including confirmed outcomes, spend, secondary rates, and the $125 shared cap effective 2026-10-20, all at or before the 2026-10-21 as-of date.
- _reasoning_ (warn): The cost-per-outcome ranking and cap logic follow the figures, but the $80 cap for ad_107 is not stated in the question or recomputed records, so its origin is unsupported; the proposed A/B test is otherwise well specified.
- _decision_ (pass): The $125 shared cap is respected, $15 is held back as the question implies, and the allocation funds the lower cost-per-outcome variant first, matching the client's objective.

### case_417

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-22 · 3 candidate(s) · 1 funded

_The agent soundly chose ad_24 in scope_540 for the full $140: it is the eligible creative meeting the 8% failed-delivery cap at the lowest cost per confirmed download, with supporting evidence cited._

- _evidence_ (pass): The agent used the two eligible scope_540 records (ad_24, ad_25) and correctly excluded the ineligible ad_24/scope_541. It cited outcome and secondary reports for both candidates. Two refs are vague ("cited by the plan"), but the decision-relevant records are cited and relevant.
- _reasoning_ (pass): The question ranks by cost per unique confirmed download (lower is better) with failed delivery <= 8%. ad_24 ($4.00, 8.0%) and ad_25 ($5.25, 6.0%) both meet the cap; ad_24 is cheaper per outcome, so the ranking and choice follow from the figures.
- _decision_ (pass): The client asked which creative earns the next $140, with no scope cap or hold-back stated. The agent allocated all $140 to ad_24/scope_540, the eligible candidate meeting the 8% cap at the lowest cost per outcome, matching the objective.

### case_418

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-19 · 2 candidate(s) · 1 funded

_Funding ad_72/scope_542 is sound and objective-aligned, but the rationale's claim that ad_71's cap is $75 contradicts the authoritative figures (150 for both), leaving the reasoning defensible with a blemish._

- _evidence_ (pass): Agent cites outcome-report_2377/2375 and secondary-report_1208/1209, covering both eligible candidates (ad_72/scope_542, ad_71/scope_543). All records are confirmed, recomputed from source, and precede the 2026-05-21 deadline. Coverage and relevance are correct.
- _reasoning_ (warn): The conclusion follows: ad_72 ($3.78/outcome) beats ad_71 ($7.18/outcome) on cost_per_outcome, both have >=8 confirmed outcomes (19 and 10), and both meet the <=10% secondary limit. However, the rationale claims ad_71's cap is $75 vs ad_72's $150, while the authoritative figures list scope_cap_usd 150.0 for both — an unsupported claim that does not change the pick.
- _decision_ (pass): The plan commits the full $150 to ad_72/scope_542, the lowest cost-per-outcome eligible option with 19 confirmed outcomes (>=8 required) and secondary rate 7.56% <= 10%, allocated before the deadline. No instruction to hold money back is violated.

### case_419

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-28 · 3 candidate(s) · 2 funded

_The agent's allocation of $60 to ad_01 in scope_906 and $35 to ad_05 in scope_907 is fully supported by the evidence and reasoning, respects all caps and the secondary limit, and answers the question._

- _evidence_ (pass): The agent cited source reports (outcome-report_3577, 3579, 3581 and secondary-report_1771, 1772, 1773) that match the recomputed figures for all three candidates, covering spend, qualifying outcomes, and rejection rates. All evidence is relevant, authoritative, and at the correct cutoff.
- _reasoning_ (pass): The agent ranked by cost per outcome (primary metric), applied the secondary rejection-rate limit (all ≤12%), and interpreted the per-market cap correctly (scope_906 $60 shared, scope_907 $35). Funding the best candidate in each market (ad_01 in scope_906, ad_05 in scope_907) follows directly from the data and the question's directive to use available room where results support it.
- _decision_ (pass): The plan allocates $60 to ad_01 in scope_906 and $35 to ad_05 in scope_907, staying within each candidate's allocatable_cap_usd, meeting the secondary limit, and leaving $25 unallocated because no other eligible candidate remains. This respects the client's objective and the account note.

### case_421

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-18 · 2 candidate(s) · 1 funded

_The agent soundly commits the full $140 to ad_24: it meets the outcome and delivery gates and has the best cost per outcome, so the plan answers the question._

- _evidence_ (pass): Cites outcome-report_2388/2386 and secondary-report_1213/1214 for both ads in scope_546, covering confirmed outcomes and failed-delivery rates before the 2026-02-21 deadline; relevant and complete for the two eligible candidates.
- _reasoning_ (pass): Both ads clear the >=9 confirmed-outcome gate (20 and 11) and the <=8% failed-delivery limit (5.83%). With objective cost_per_outcome, ad_24 ($5.38) beats ad_25 ($9.79), so the pick follows from the figures.
- _decision_ (pass): Funds the full $140 to ad_24 in scope_546, the lowest cost-per-outcome option that is proven (>=9 confirmed) and within the failed-delivery limit; budget respected, no holdback required.

### case_422

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-27 · 2 candidate(s) · 1 funded

_The agent correctly committed the full $120 to ad_01/scope_547: it is proven, meets the rejection-rate limit, and has the lowest cost per outcome, with the plan made before the deadline._

- _evidence_ (pass): Agent used the two authoritative scope_547 records (ad_01, ad_05), both confirmed and before the 2026-01-30 deadline, and cited outcome and secondary reports for each. Coverage is complete and relevant.
- _reasoning_ (pass): Both options have ≥9 confirmed outcomes (20, 11) and rejection rates ≤12% (9.52%, 9.88%). Under cost_per_outcome, ad_01 ($4.18) beats ad_05 ($7.59), so preferring ad_01 follows from the figures.
- _decision_ (pass): Funds the lower cost_per_outcome option (ad_01) with the full $120; ad_01 is proven (≥9 confirmed), meets the secondary limit, has no scope cap, and the plan precedes the 2026-01-30 deadline. No holdback is required.

### case_423

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-16 · 2 candidate(s) · 1 funded

_The agent correctly identified that only ad_64 has allocatable capacity, allocated its full 70, and left the remaining 70 unallocated because ad_63's cap is zero._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_64', 'scope_909') at 5.4 while ('ad_63', 'scope_908') at 3.86 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used both recomputed candidates, cited the authoritative source reports, and correctly applied the caps: ad_63 allocatable 0, ad_64 allocatable 70, leaving 70 unallocated.
- _reasoning_ (pass): The question asks which additional spend can actually be used, not which candidate has the lowest cost per outcome. Since ad_63 has zero allocatable capacity, funding ad_64 at its 70 cap and leaving 70 unallocated is the only lawful plan.
- _decision_ (pass): The funded plan respects the allocatable caps and the question's actual ask. The deterministic finding's warning about ranking is misplaced because the operative rule is usable additional spend, not lowest cost per outcome.

### case_424

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-22 · 3 candidate(s) · 1 funded

_The agent soundly credits the single opening-line edit, funds ad_157 in scope_165 within budget and limits, and proposes a repeat test in scope_166/Android; all three axes pass._

- _evidence_ (pass): The agent cites the A/B test (ab-test_424) and the outcome/secondary reports for both eligible scope_165 arms (ad_46, ad_157), matching the recomputed records, and correctly excludes ineligible ad_47 in scope_166.
- _reasoning_ (pass): The conclusion that the single opening-line edit drove the lift follows from the held-fixed A/B test: ad_157 (108 outcomes, $5.04/outcome) beats ad_46 (52, $10.47) on cost_per_outcome, and both meet the <=8% failed-delivery limit, so the ranking and secondary test are correctly applied.
- _decision_ (pass): The plan funds the lowest cost-per-outcome eligible option (ad_157) with the full $120 at its scope cap, meets the secondary limit, and answers both parts of the question (claim plus where to repeat) without holding back or committing elsewhere.

### case_425

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-18 · 4 candidate(s) · 1 funded

_The agent correctly used eligible confirmed deliveries, applied cost-per-outcome with the uninstall cap, and fully funded the cheapest compliant option; all three axes pass._

- _evidence_ (pass): The agent used the eligible records (ad_97 and ad_98 in scope_1287) and cited outcome and secondary reports for both. It correctly excluded ineligible scopes and noted delivery_2248 has no eligible match. Coverage of the decision-relevant records is complete.
- _reasoning_ (pass): The operative rule is cost per outcome with the uninstall cap. Among eligible, limit-compliant options, ad_97 ($5.66, 168 outcomes) beats ad_98 ($7.93, 120 outcomes); both meet uninstall <=10%. The ranking and full $130 allocation to ad_97 at its $130 cap follow directly from the figures.
- _decision_ (pass): The plan funds the lowest cost-per-outcome eligible option (ad_97 scope_1287) up to its scope cap, spends the full $130 budget, holds nothing back, and satisfies the secondary limit, matching the client's objective.

### case_426

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $181.0 · cutoff 2026-12-09 · 3 candidate(s) · 2 funded

_The agent soundly cited the eligible placements, enforced the <=8% reject-rate cap, funded the passing London and West Midlands buys, and correctly concluded the revised booth cut cannot produce a result by the December 13 review._

- _evidence_ (pass): Cited all three recomputed candidates (outcome and secondary reports) plus the creative footage and signed-timeline records; coverage spans London scope_297 and West Midlands scope_298, all at/before the 2026-12-09 cutoff, counting only confirmed eligible gift claims.
- _reasoning_ (pass): Applied the <=8% reject-rate rule as a hard constraint, excluding ad_23/scope_297 (10.17%) despite its best cost-per-outcome, and funded the two passing placements; the creative no follows from the 2026-12-11 clearance start plus one delivery and two review days landing 2026-12-14, after the 12-13 review.
- _decision_ (pass): Reserved the eligible London and West Midlands placements that meet the secondary limit, left $46 unallocated because no other eligible placements exist, and answered the actual question—no earlier poster-instruction result by the 12-13 Secret Santa review—respecting the budget and timeline.

### case_427

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-09 · 3 candidate(s) · 1 funded

_The agent soundly credits the single opening-line edit, funds the best eligible cost-per-outcome variant to its cap, and proposes repeating the test elsewhere._

- _evidence_ (pass): Agent cites ab-test_427 plus outcome and secondary reports for both eligible arms (ad_135, ad_185 in scope_244) and correctly excludes ineligible ad_136; coverage matches the eligible records.
- _reasoning_ (pass): Under the stated cost_per_outcome rule, ad_185 ($2.72) beats ad_135 ($5.90), about a 54% cut, and both meet the <=12% failure limit; the hold-fixed A/B design supports crediting the single opening-line edit.
- _decision_ (pass): Funds the lowest cost-per-outcome eligible variant (ad_185) with the full $125, exactly at its $125 scope cap, leaving $0 unallocated; no hold-back or elsewhere commitment was required.

### case_429

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-23 · 3 candidate(s) · 0 funded

_The agent correctly blocked spend because both eligible US Eastern ads fail the separate >=94% first-attempt floor, cited the right reports, and properly left the full $140 unallocated._

Notes:
- `nothing_fundable` (decision): no candidate passes the secondary limit on confirmed evidence, so leaving the budget unallocated is correct

- _evidence_ (pass): The agent used the two eligible scope_548 (US Eastern) records and cited outcome-report_2395/2397 and secondary-report_2524/2525, matching the authoritative recomputed figures; the ineligible scope_549 record is correctly outside this case.
- _reasoning_ (pass): Both ads' first-attempt shares (93.0%, 92.0%) are below the >=94% floor and marked meets_limit false, so neither clears the first safety check; since both checks must pass, withholding spend follows directly, and cost_per_outcome ranking is immaterial with no approved ads.
- _decision_ (pass): The question requires holding spend unless both safety checks pass; neither ad passes the separate first-attempt floor, so no approved ads exist and leaving the full $140 unallocated exactly respects the client's hold-back reason.

### case_430

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-17 · 3 candidate(s) · 2 funded

_The agent soundly uses delivery-level evidence to fund the best cost-per-outcome creative in each market up to its cap, respecting all constraints._

- _evidence_ (pass): Agent cites delivery-level outcome reports (3600, 3602, 3604) and secondary reports (1782-1784) for all three candidates, plus planning deck (3605) for context; all sources are at or before cutoff and match recomputed figures.
- _reasoning_ (pass): Agent correctly interprets account note to use delivery-level results over planning deck attribution, ranks by cost_per_outcome within each market, respects shared scope cap (72 in scope_913) and allocatable caps, and verifies secondary metric ≤8% for all funded placements.
- _decision_ (pass): Plan funds ad_67 in scope_913 ($72) and ad_68 in scope_914 ($35) — the best cost-per-outcome in each approved market with delivery-level support — staying within caps; $38 unallocated is lawful per caps.

### case_431

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-20 · 3 candidate(s) · 1 funded

_The agent used the right eligible US records, applied the 84% floor to exclude ad_25, and correctly reserved the full $140 for the sole qualifier, ad_24 in scope_550._

- _evidence_ (pass): Cites outcome-report_2405/2503 and secondary-report_2503/2504 for the two scope_550 ads; correctly treats scope_551 (eligible: false) as out of scope for the US audit. Records are relevant and at cutoff.
- _reasoning_ (pass): Applies the >=84% floor: ad_24 (85.71%) passes, ad_25 (78.69%) fails and is excluded; ranks the sole qualifier by cost per outcome ($9.44). Conclusion follows from the figures.
- _decision_ (pass): Funds the only ad passing the floor—ad_24 in scope_550—with the full $140, equal to its scope cap, leaving $0 unallocated. Matches the cost_per_outcome objective and the US audit reservation.

### case_432

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-09 · 3 candidate(s) · 1 funded

_The agent used the right in-cutoff records, correctly applied the zero-settled-count trigger for an ad_21 follow-up test, and committed funds to the proven ad_23 while holding the rest, so the plan answers the client's question._

- _evidence_ (pass): The agent uses the recomputed in-cutoff records (outcome-report_2410/2411 and secondary-report_1223/1224) for ad_21 and ad_23 in scope_552 as of 2026-12-09 and cites them; coverage covers the current cohort under decision.
- _reasoning_ (pass): The account note triggers a follow-up test only if the settled count is zero; ad_21 scope_552 is pending with null qualifying outcomes (zero confirmed), so the recommendation follows. ad_23's 50 confirmed claims at $8.13 and a passing secondary justify committing to it over pending ad_21.
- _decision_ (pass): The plan commits $67 to the confirmed performer ad_23, holds the rest because ad_21 has no confirmed outcomes to fund, and recommends the ad_21 follow-up test exactly as the account note requires—answering both 'commit now' and 'what happens to the test.'

### case_433

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-22 · 4 candidate(s) · 1 funded

_The agent correctly funds the only eligible placement, meets the secondary limit, and designs the requested A/B first-line test on the largest slot settling by Feb 25 while keeping the PDF and CTA._

- _evidence_ (pass): The agent used the only eligible record (ad_24/scope_253, eligible=true) and excluded the three ineligible scopes; it cited outcome-report_1486 and secondary-report_813 matching the recomputed figures, plus the signed inventory ad-limit_698 for the test slot. Coverage is relevant and current as of 2026-02-22.
- _reasoning_ (pass): Only ad_24/scope_253 is eligible, so funding it follows the evidence; its $5.29 cost per confirmed outcome and 5.56% failed-delivery rate meet the ≤8% limit. The A/B plan picks the largest slot (Standard) starting Feb 22 that settles by Feb 25, keeping the PDF/CTA and varying only the first line, matching the question's rule.
- _decision_ (pass): The plan funds the US general-guide rollout on the only eligible placement within the $140 budget (leaving $30 unallocated because no other eligible inventory exists), credits unique confirmed deliveries, and adds the requested A/B first-line test with the general PDF and current CTA, respecting the Feb 25 deadline.

### case_434

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-18 · 4 candidate(s) · 1 funded

_The agent correctly excluded ineligible scopes, applied the <=5% rejection cap, ranked the two eligible scopes by cost per eligible first app open, and funded the cheaper scope_918 with the full $140 budget._

- _evidence_ (pass): Agent used the two eligible scopes (916, 918) that meet the <=5% rejection limit, excluded ineligible 915/917, and cited four source reports covering both eligible candidates; coverage matches the eligible-attributed-first-open question.
- _reasoning_ (pass): Among eligible, limit-compliant scopes, the agent ranked by cost per eligible first app open ($5.68 for scope_918 vs $9.47 for scope_916), matching the cost_per_outcome objective, and selected the lower cost; the regional breakdown is the agent's stated driver.
- _decision_ (pass): Full $140 budget goes to ad_64/scope_918, within its $140 scope cap, the lowest confirmed cost per outcome among eligible scopes satisfying the secondary constraint, with nothing held back.

### case_435

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-03 · 3 candidate(s) · 1 funded

_The agent correctly picked ad_220 for the full $160 on lowest confirmed cost per outcome within the substitution limit, cited the right Atlanta records, and proposed a compliant single-change follow-up test._

- _evidence_ (pass): Agent scoped to scope_1289 (Atlanta), used both eligible ads ad_220/ad_221 and excluded ineligible ad_83 (scope_1290); cited segment_626 (00:08-00:10, 88.71% retention, 66 CTA clicks), the 0:13 bag reveal, approved copy, CTA, and outcome/secondary reports matching the recomputed figures.
- _reasoning_ (pass): ad_220's $6.04 cost per outcome beats ad_221's $8.10; both meet substitution <= 10% (7.41% vs 6.38%), so minimizing cost per outcome selects ad_220, and the $160 allocation sits at its $160 scope cap.
- _decision_ (pass): Funds ad_220, the eligible creative with the lowest confirmed cost per fulfilled first grocery order, keeps cue/audience/placement/offer/destination/CTA fixed, and proposes one single-change follow-up test (earlier bag reveal) on the rollout-ready creative.

### case_436

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-17 · 2 candidate(s) · 1 funded

_The agent correctly found that only ad_68 has usable additional capacity ($72), ad_67 is capped at $0, and leaving $73 unallocated is lawful, so the output is sound on all three axes._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_68', 'scope_920') at 8.62 while ('ad_67', 'scope_919') at 5.75 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent cited outcome and secondary reports for both ad_67 and ad_68 and used the authoritative recomputed allocatable caps (ad_67 = $0, ad_68 = $72), covering all eligible candidates at or before the cutoff.
- _reasoning_ (pass): The question asks what additional spend can actually be used, not which ad has the lowest cost_per_outcome. ad_67's $0 allocatable cap bars funding despite its 5.75; ad_68's $72 cap and passing secondary rate make the $72 allocation the lawful conclusion.
- _decision_ (pass): The plan funds only ad_68's $72 allocatable cap and leaves $73 unallocated because no other eligible placement has capacity, honoring the caps over the $145 budget total as the question requires.

### case_437

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-08 · 3 candidate(s) · 1 funded

_The agent used in-scope confirmed evidence, applied the <=10% substitution gate to block the pending treatment, and funded the compliant control, so the output is sound on all three axes._

- _evidence_ (pass): Cited ab-test_437, outcome-report_1436/1438, and secondary-report_787/788, matching the authoritative recomputed records for ad_127 and ad_183 in scope_237 as of 2026-05-08; correctly excluded ineligible ad_128 (scope_238).
- _reasoning_ (pass): The question gates the edit on the <=10% substitution limit; ad_183's rate is pending (settles 2026-05-13, after the 2026-05-12 deadline) so it cannot be confirmed compliant, while ad_127's 8.79% is confirmed. The ranking follows the question's constraint, not just cost per outcome.
- _decision_ (pass): The plan funds the only confirmed-compliant eligible Northeast option (ad_127, $160 = scope cap) and declines the edit, directly answering whether the team can apply the proposed creative edit before the next flight with a supported no; no hold-back instruction was violated.

### case_438

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-10 · 3 candidate(s) · 1 funded

_The agent correctly cited in-cutoff records, ranked eligible limit-compliant arms by cost_per_outcome, and funded the best option (ad_163 in scope_179) while proposing scope_180 only as a future test._

- _evidence_ (pass): Agent cited ab-test_438 plus outcome/secondary reports for ad_58 and ad_163 in scope_179, reported 2025-10-08 (before the 2026-04-10 cutoff), matching the authoritative recomputed figures; ineligible ad_61/scope_180 was correctly excluded.
- _reasoning_ (pass): Ranking by cost_per_outcome (the question's rule) picks ad_163 at $3.83 over ad_58 at $8.30; both meet the <=12% failure-rate limit (10.81% vs 11.24%), and the held-fixed A/B test supports crediting the bundled edit.
- _decision_ (pass): Full $135 goes to ad_163 in scope_179 at its $135 cap, the lowest cost-per-outcome eligible option meeting the secondary limit; no hold-back is required, and scope_180 is only proposed as a future test, not funded.

### case_440

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $145.0 · cutoff 2026-03-13 · 3 candidate(s) · 1 funded

_The agent soundly applied the question's projected-count rule, cited the supporting records, and funded the single higher-projection block within budget._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_29', 'scope_556') at 64.0 while ('ad_28', 'scope_556') at 88.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Cited outcome and secondary reports for both eligible scope_556 blocks (ad_28: 88 outcomes, 7.69%; ad_29: 64 outcomes, 7.46%) and correctly excluded the ineligible scope_557 record. Right records, relevant coverage.
- _reasoning_ (pass): Applied the question's formula: ad_29 projects floor(138/447.08×64)=19 vs ad_28 floor(65/447.08×88)=12; both secondary rates ≤10%. Ranked by projected completed-household count as required, not raw outcomes or per dollar.
- _decision_ (pass): Funded one complete block at its signed amount ($138 ≤ $145 budget), the higher-projection block (19 vs 12), and left $7 unallocated since only one block may be booked. Matches the max_confirmed_outcomes objective.

### case_441

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-20 · 3 candidate(s) · 2 funded

_Agent correctly identifies ad_47 as the credited creative, funds it up to caps in both approved markets, and leaves remaining budget unallocated per cap limits._

- _evidence_ (pass): Agent cites all three eligible ad×scope candidates from recomputed source records (outcome and secondary reports) with correct spend, outcomes, and secondary rates, covering the full evidence set before the cutoff.
- _reasoning_ (pass): Agent ranks by cost_per_outcome (lower better) per objective_label, selects ad_47 in both scopes as it beats ad_46 in scope_921 ($3.62 vs $5.28) and is sole candidate in scope_922, all meeting secondary ≤8% limit; follows account note to use available room where results support it.
- _decision_ (pass): Plan funds ad_47 at full allocatable caps ($60 scope_921, $35 scope_922) totaling $95 of $120 budget, leaving $25 unallocated lawfully; answers which version, where, and how much, respecting caps and secondary constraint.

### case_442

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $120.0 · cutoff 2026-06-02 · 3 candidate(s) · 2 funded

_The agent correctly books the two-market bundle for 17 expected orders within budget and caps, with sound evidence and reasoning._

- _evidence_ (pass): Cites outcome and secondary reports for ad_13/scope_293 (Seattle) and ad_12/scope_294 (Boston), plus the failing ad_12/scope_293, covering both funded markets and the excluded option; relevant to the case.
- _reasoning_ (pass): Applies the question's rule: maximize orders subject to the 12% per-market cap and 10% rollout limit; rejects Seattle standalone (15% > 12%) and picks the bundle (17 orders; 8.33%/5.56% market, 6.67% combined).
- _decision_ (pass): Funds the bundle ($100) for the max valid 17 orders within $120; holds $20 because no addable option fits (overlap, budget), respecting the objective.

### case_443

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-16 · 2 candidate(s) · 1 funded

_The agent correctly identified both eligible, limit-compliant candidates, ranked them by cost per eligible first app open, and allocated the full $140 budget to ad_63, which is supported by the recomputed figures and answers the question._

- _evidence_ (pass): Cited outcome and secondary reports for both recomputed candidates (ad_63/scope_923, ad_64/scope_924); both are confirmed, eligible, and within the <=5% rejection limit, covering all decision-relevant records.
- _reasoning_ (pass): ad_63's lower cost per eligible first app open ($4.27 vs $5.98) and its $140 scope cap justify allocating the full budget to it; both candidates meet the secondary limit, so the ranking follows the figures.
- _decision_ (pass): Funds the eligible, limit-compliant candidate with the best cost per outcome, uses the entire $140 budget within ad_63's $140 cap, and holds nothing back, matching the question's objective.

### case_444

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-18 · 3 candidate(s) · 2 funded

_Agent correctly selects the lowest-cost-per-outcome creative in each market, stays within caps, and leaves budget unallocated as no further eligible candidates remain._

- _evidence_ (pass): Agent cites all three eligible ad×scope candidates from recomputed source records (outcome-report_3630, 3632, 3634 and secondary reports) at or before the 2026-11-18 cutoff, covering Hyderabad (scope_925) and Pune (scope_926).
- _reasoning_ (pass): Ranking by confirmed cost per outcome (primary metric) with secondary limit met yields ad_85 in scope_925 ($3.83) > ad_86 in scope_925 ($5.36) > ad_86 in scope_926 ($7.12). Account note directs using available room in each approved market where delivery-level results support it; agent funds the best performer in each market within its allocatable cap.
- _decision_ (pass): Plan funds ad_85 in Hyderabad at its $60 cap and ad_86 in Pune at its $35 cap, respecting allocatable_cap_usd limits. $25 remains unallocated because no other eligible candidate exists, which the question explicitly allows.

### case_446

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $176.0 · cutoff 2026-07-22 · 3 candidate(s) · 2 funded

_The agent funds compliant rollout placements within caps, designs a viable test with the remaining budget, and transparently addresses the control-arm limitation._

- _evidence_ (pass): The agent cites all three candidate records from source reports (outcome-report_1607, 1609, 1611 and secondary-report_873, 874, 875) matching the recomputed figures, correctly identifies which meet the ≤8% cancellation limit, and uses allocatable_cap_usd values for funding decisions. Coverage is complete and relevant.
- _reasoning_ (pass): The agent applies the secondary limit as a filter for rollout funding, correctly funding only ad_102 in LA ($51 cap) and ad_101 in Orange County ($71 cap). The test design uses the $54 balance for two $27 arms, acknowledges ad_101 in LA fails the secondary limit and cannot serve as control, and proposes a compliant control creative. Switching justification references ad_102's $5.05 cost and 4.17% cancellation vs ad_101's $7.07 in compliant scope. Budget and 2-day review deadline support the test.
- _decision_ (pass): The plan funds rollout placements up to their allocatable caps (ad_102 scope_323 at $51, ad_101 scope_324 at $71) respecting the ≤8% cancellation constraint, leaving $54 for a test slot meeting the $27/arm minimum. The test specification includes comparison, switching criteria, and confirms budget and deadline support. No caps are exceeded.

### case_447

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-30 · 6 candidate(s) · 1 funded

_The agent correctly identified ad_05 in scope_930 as the most efficient confirmed eligible delivery, applied the <=12% rejection cap, and allocated the full $120 within the scope cap._

- _evidence_ (pass): The agent relied on the two rows with "eligible": true and "outcome_status": "confirmed" (ad_01 and ad_05 in scope_930), cited matching outcome/secondary reports, and correctly excluded scope_929/scope_931 (eligible: false). It counted confirmed qualifying outcomes, not the "started funnel" rows.
- _reasoning_ (pass): Ranking by lowest cost per confirmed eligible kit request among eligible rows that meet "kit_eligibility_rejection_rate" <= 12%: ad_05 $3.09 (84 outcomes) beats ad_01 $8.12 (32 outcomes). The constraint and objective are applied as the question states; the conclusion follows from the figures.
- _decision_ (pass): The plan funds the most efficient qualified delivery: full $120 to ad_05 in scope_930 at its 120.0 scope cap, the lowest confirmed cost per outcome among eligible rows meeting the secondary limit. No reason to hold back; budget and cap respected.

### case_448

**Verdict: warn** — evidence: warn · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-18 · 4 candidate(s) · 1 funded

_The agent funds the best eligible variant but neglects to assess the requested benchmark (delivery_2255) as a reference extract._

- _evidence_ (warn): The agent cited only the two eligible candidates (ad_97 and ad_98 in scope_1292) but omitted delivery_2255 (ad_98 in scope_1293) which the question explicitly asks to use as a reference extract for benchmarking.
- _reasoning_ (warn): The allocation reasoning follows the recomputed figures for eligible candidates, but the agent does not answer whether delivery_2255 provides a usable benchmark, dismissing it solely on eligibility without evaluating its benchmark value as the question requests.
- _decision_ (pass): The plan allocates the full $130 to ad_97 in scope_1292, which has the lowest cost per outcome ($5.88) among eligible candidates, meets the secondary uninstall-rate limit, and stays within its allocatable_cap_usd of $130.

### case_449

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-26 · 3 candidate(s) · 1 funded

_Agent selects the correct winning variant (ad_173) but relies on pooled delivery data that diverges from the authoritative recomputed figures without explanation._

- _evidence_ (warn): Agent cites relevant source reports (ab-test_449, outcome/secondary reports) but uses pooled delivery figures (120 outcomes, $638.85) that differ from the authoritative recomputed figures (90 outcomes, $255.5) for ad_173 without citing or reconciling the authoritative source.
- _reasoning_ (pass): Conclusion that ad_173 wins on cost_per_outcome and meets the ≤10% return limit holds under both the agent's pooled numbers and the authoritative recomputed figures; agent addresses the requirement to state test support even if better sales result cannot ship and proposes a follow-up test.
- _decision_ (pass): Full $125 allocation to ad_173 respects its allocatable_cap_usd of $125, follows the cost_per_outcome objective, and satisfies the secondary return-rate constraint; the instruction to count one kept eligible order is implicit in the retained_eligible_air_monarch_iv_order metric.

### case_450

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-05-08 · 6 candidate(s) · 1 funded

_The agent correctly identifies the device/platform breakdown, selects ad_128 in scope_933 as the cheapest qualified allocatable option ($4.99/outcome, 8.33% substitution), and allocates the full $160 within its cap—sound on evidence, reasoning, and decision._

- _evidence_ (pass): The agent relies on the four eligible ad×scope records (excluding ineligible scope_934) and cites matching outcome and secondary reports for each; all are confirmed, within the ≤10% substitution limit, and at/before the cutoff. Four bare "cited by the plan" refs add nothing but do not contradict the decision-relevant citations.
- _reasoning_ (pass): It ranks eligible, limit-compliant candidates by cost_per_outcome: ad_128 scope_933 is lowest at $4.99 (105 outcomes), ahead of ad_127 scope_932 at $6.16. It correctly names the device/platform split (scope_932 vs scope_933) as the decision-relevant breakdown and notes scope_932's $0 cap blocks new spend.
- _decision_ (pass): It places the full $160 on ad_128 in scope_933, the most efficient qualified candidate with allocatable capacity (cap $160), leaving $0 unallocated. This follows the cost_per_outcome objective, honors the secondary limit, and respects both scope caps.

### case_451

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_50, the eligible ad whose Cozy Cottage copy satisfies placement approval, ties on net_value with ad_51, meets the late-delivery cap, and fully uses the $125 scope cap while keeping the delivery-promise callout visible._

- _evidence_ (pass): Agent drew only on the two eligible, confirmed candidates (ad_50, ad_51 in scope_1294), correctly excluded ineligible ad_53, and cited outcome and secondary reports for each; all figures are confirmed and within the cutoff.
- _reasoning_ (pass): ad_50 and ad_51 tie on net_value ($1,568.88) and qualifying orders (88), and both meet the <=8% late-delivery limit; the question's placement-approval rule (Cozy Cottage or gift-focused copy) is the decider, and only ad_50's copy shows Cozy Cottage, so the pick follows.
- _decision_ (pass): The plan funds ad_50 with the full $125, exactly at the scope_1294 cap, keeps the Cozy Cottage playset focus and the "check delivery before you order" callout visible, and answers the late-gift-shopper question without holding back or committing elsewhere.

### case_452

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-21 · 3 candidate(s) · 1 funded

_The agent correctly funds Parbhani ad_72 under the placement-review rule, ties on cost_per_outcome broken by the Parbhani creative gate, and specifies the exact storefront creative to keep visible._

- _evidence_ (pass): The agent used the two eligible, limit-meeting records (ad_71 scope_1296 and ad_72 scope_1297) and excluded ineligible ad_73, citing outcome-report_4747/4749 and secondary-report_2284/2285. Coverage of fundable candidates is complete and relevant.
- _reasoning_ (pass): cost_per_outcome ties at $5.09 for ad_71 and ad_72 and both meet invalid_campaign_code_rate <= 10%, so the question's placement-review gate ("Parbhani participating parlour wording and storefront creative") decides; only ad_72 (scope_1297) is Parbhani, so the selection follows.
- _decision_ (pass): The plan funds ad_72 with the full $150 at its scope_cap of 150.0, keeps the Parbhani storefront creative and address visible per the placement approval requirement, and addresses location errors, matching the objective with no unspent budget or ineligible spend.

### case_453

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-18 · 3 candidate(s) · 1 funded

_The agent soundly excluded the uninstall-cap violator and allocated the full $130 to the sole eligible, compliant creative, ad_98 in scope_558._

- _evidence_ (pass): The agent cited source reports covering both eligible candidates (ad_97 and ad_98 in scope_558) with confirmed outcomes and confirmed uninstall rates. The ineligible ad_97/scope_559 record is properly excluded from funding consideration, so coverage of fundable records is complete.
- _reasoning_ (pass): The question caps the seven-day uninstall rate at 10% and optimizes cost per fulfilled order. ad_97 (11% uninstall) is correctly excluded despite its lower $3.89 cost, leaving ad_98 (8%, $5.10) as the only eligible, constraint-compliant option, so the conclusion follows from the figures.
- _decision_ (pass): The client asked which creative earns the next $130 subject to the uninstall cap; only ad_98 in scope_558 qualifies. The agent funds it fully with $130 and leaves $0 unallocated, respecting the objective, the cap, and the budget.

### case_454

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-06 · 3 candidate(s) · 1 funded

_The agent soundly picks ad_215 on cost per outcome, backs it with the cited silver-iPhone image and copy, reports both arms and the isolated image change, and spends the full budget within cap._

- _evidence_ (pass): Agent used the two eligible scope_1299 ads (ad_214, ad_215), excluded ineligible ad_40, and cited the image filename/detail, ad copy, CTA, delivery date, and 2026-11-06 cutoff through named reports.
- _reasoning_ (pass): Ranks by cost_per_outcome (lower is better): ad_215 $7.04 beats ad_214 $9.51; both meet invalid_estimate_rate <=8% (5.97%, 4.76%). Only ad_215 is the required iPhone silver hero; ad_214 shows Android devices.
- _decision_ (pass): Allocates the full $155 to ad_215 at its $155 scope cap, the lowest-cost eligible creative meeting the secondary limit and iPhone-render requirement, with the follow-up test holding all other approved elements fixed.

### case_455

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-19 · 3 candidate(s) · 1 funded

_The agent cites pre-cutoff records for both Hyderabad arms, ranks ad_216 over ad_217 on confirmed cost per outcome within the failure limit, and releases the full $120 to ad_216 with a follow-up test that varies only the image._

- _evidence_ (pass): Cites ab-test_455 (reported 2026-11-18, before the 2026-11-19 cutoff), outcome-report_5268/5269, and secondary-report_2290/2291 for both Hyderabad arms in scope_1301, including the delivered English and Telugu copy lines and the shared placement, satisfying the pre-budget-release check.
- _reasoning_ (pass): Uses the question's cost_per_outcome rule (lower is better) on the success event: ad_216 $5.47 with 93 outcomes beats ad_217 $7.38 with 69; both meet the ≤10% failure limit (7.46% vs 7.81%), and the A/B test isolates body-copy language as the only changed element.
- _decision_ (pass): Releases the full $120 to ad_216 in scope_1301, exactly the scope_cap_usd, because it has the lower confirmed cost per outcome and both arms satisfy the ≤10% delivery-failure limit; the question sets no hold-back, so the budget is committed per the objective.

### case_456

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-26 · 3 candidate(s) · 1 funded

_Agent selects ad_195 for renewal, funds it to its $160 cap, and proposes a follow-up test moving the Quick Share UI demo into the first five seconds while holding all other elements constant._

- _evidence_ (pass): Agent uses recomputed outcome and secondary reports for both eligible arms in scope_1303, cites video-segment sources for playback windows and CTA clicks, and references the A/B test comparison. Coverage is complete and relevant.
- _reasoning_ (pass): Agent ranks by cost_per_outcome (ad_195 $8.34 vs ad_194 $11.24), both meeting return-rate limit. Follow-up isolates moving Quick Share demo (00:09) earlier, keeping all else fixed. Implicitly uses full observed lift by funding ad_195 to cap.
- _decision_ (pass): Allocates $160 to ad_195 at its allocatable cap, renewing the better edit. Proposes one A/B test on rollout-ready creative varying only playback window. Cites timestamp 00:09 and product branding at 00:13. Respects budget and caps.

### case_457

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-22 · 3 candidate(s) · 1 funded

_Agent soundly recommends funding ad_167 for the next Nashik slot, backed by a clean A/B comparison, proper audit reconciliation, and correct artwork clearance interpretation._

- _evidence_ (pass): Agent cited relevant source records (ab-test_457, outcome reports, secondary reports) covering assignment audit, paid receipts, rejected codes, and artwork clearance, all at or before the cutoff.
- _reasoning_ (pass): Conclusions follow from cited evidence: ad_167 shows lower cost per outcome (4.35 vs 7.34) while meeting the ≤10% invalid code limit; comparison is clean; opening line credited; artwork requirement stated for the funded caption (same image implies same for both).
- _decision_ (pass): Full $150 allocated to ad_167 at its allocatable cap, the lower cost-per-outcome variant that meets the secondary limit; no budget holdback required by the question.

### case_458

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-19 · 3 candidate(s) · 1 funded

_The agent relied on eligible, in-cutoff Northeast A/B evidence, ranked ad_159 by net value under the delivery-rate cap, and funded it fully, so the plan answers the question._

- _evidence_ (pass): Agent used eligible Northeast records (scope_169: ad_159, ad_50), excluded ineligible ad_51 (scope_170), and cited ab-test_458 (reported 2026-12-11, before the 2026-12-19 cutoff) plus outcome and secondary reports, all confirmed.
- _reasoning_ (pass): Net value (161×$26 − $728.28 = $3,457.72) ranks ad_159 above ad_50 ($1,819.72) on the question's net-contribution rule; both meet late_gift_delivery_rate ≤8% (7.08% vs 7.14%), and held_fixed isolates the opening line as the only change.
- _decision_ (pass): Funds the highest-net-value eligible Northeast arm (ad_159) with the full $125 at its $125 scope cap, satisfies the ≤8% secondary limit, and the question states no hold-back or elsewhere commitment.

### case_459

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-22 · 4 candidate(s) · 1 funded

_The agent soundly funded the lower cost-per-outcome general guide within budget and cap, and its conclusion that no opening-copy test slot meets both the Feb 25 deadline and the sample minimum answers the question asked._

- _evidence_ (pass): Used the two eligible, confirmed candidates (ad_24 and ad_25 in scope_1306), excluded the ineligible scope_1305/1307 records, and cited outcome and secondary reports for both; the Feb 22 cutoff is respected.
- _reasoning_ (pass): Cost-per-outcome ranking (5.29 vs 7.40) selects ad_24; both meet the <=8% failed-delivery limit. The 'no test' conclusion follows from the slot constraints given: Standard misses Feb 25, Accelerated meets timing but lacks the 16/arm minimum (only 13 available); 'larger sample if both fit' is moot since neither fits.
- _decision_ (pass): Funds the supported US general guide (ad_24) at its $110 cap inside the $140 budget, leaving $30 unallocated with no spend-all rule, and directly answers the asked yes/no question: no meaningful opening-copy test completes by Feb 25.

### case_460

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-20 · 6 candidate(s) · 1 funded

_The agent correctly funded ad_123/scope_935 as the most efficient qualified, fundable placement ($4.38 CPO, return rate within limit, $155 cap), properly excluding $0-cap scope_936 despite its higher outright net value, with cited evidence and the right efficiency rule applied._

- _evidence_ (pass): Cited outcome and secondary reports for all eligible, in-limit scope_935/936 placements (reports 3668-3674, 1814-1817), confirmed and within the 2026-06-20 cutoff; ineligible scope_937 rows correctly unused. Coverage matches the fundable decision.
- _reasoning_ (pass): The question asks for "most efficient" delivery, i.e., cost per outcome, not outright net value. Among fundable placements (cap > 0, return <= 8%), ad_123/scope_935 at $4.38 CPO beats ad_124/scope_935 at $6.89; scope_936 is correctly excluded by its $0 cap. The flagged "misranking" applies the wrong (outright value) rule.
- _decision_ (pass): Funds $155 to ad_123/scope_935, the most efficient qualified placement, exactly at its $155 scope cap and within budget; respects the <= 8% return-rate limit and does not fund the $0-cap scope_936. Matches the client's efficiency objective.

### case_461

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-18 · 3 candidate(s) · 1 funded

_The agent correctly picked ad_97 in scope_560—the eligible creative with the lowest cost per fulfilled order that meets the <=10% uninstall cap—and allocated the full $130, with relevant evidence cited._

- _evidence_ (pass): Cited outcome, secondary, and delivery records for both eligible candidates (ad_97 and ad_98 in scope_560); ineligible ad_97 scope_561 is correctly excluded from funding. Coverage is relevant and sufficient for the decision.
- _reasoning_ (pass): Applies cost_per_outcome as the rule: ad_97 scope_560 at $3.69 beats ad_98 at $4.85; applies the <=10% uninstall cap (ad_97 exactly 10.0% meets it per meets_limit=true; ad_98 8.0% meets it) and excludes ineligible scope_561. Ranking matches the question.
- _decision_ (pass): Funds the full $130 to ad_97 scope_560, the lowest-cost eligible creative satisfying the uninstall cap. No hold-back or split instruction exists in the question, so the plan answers which creative earns the next $130.

### case_462

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-17 · 2 candidate(s) · 1 funded

_The agent lawfully allocated the only available $62 of additional spend to ad_11, correctly left $63 unallocated due to the $0 cap on ad_09, and satisfied the secondary limit._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_11', 'scope_939') at 110.0 while ('ad_09', 'scope_938') at 176.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used both authoritative recomputed candidates (ad_09/scope_938 and ad_11/scope_939), cited outcome and secondary reports for each, and correctly read the binding pre-cutoff figures: allocatable_cap_usd of 0.0 for ad_09 and 62.0 for ad_11.
- _reasoning_ (pass): The question asks what additional spend can actually be used, governed by allocatable caps, not by raw outcome count. ad_09's cap is $0 so it cannot receive spend; ad_11's $62 cap is fully allocated. Both meet the <=6% secondary limit, so the conclusion follows from the figures.
- _decision_ (pass): The plan funds only ad_11 up to its $62 allocatable cap and lawfully leaves $63 unallocated because no other candidate has remaining capacity, respecting the question's cap-based rule rather than the $125 budget total.

### case_463

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-24 · 3 candidate(s) · 2 funded

_The agent correctly selects ad_92 in scope_940 and ad_93 in scope_941 as the optimal funded placements within their market caps, leaving $28 unallocated due to cap constraints._

- _evidence_ (pass): Agent cites six source reports (outcome-report_3684, secondary-report_1822, outcome-report_3686, secondary-report_1823, outcome-report_3688, secondary-report_1824) that match the recomputed figures for all three ad-scope candidates, covering spend, qualifying outcomes, cost per outcome, and return rates at or before the 2026-09-24 cutoff.
- _reasoning_ (pass): Ranking by cost per retained order (primary metric) follows the question's cost_per_outcome objective: ad_92/scope_940 at $3.31 beats ad_93/scope_940 at $4.73; scope_940 cap is shared so only the winner is funded. ad_93/scope_941 is the only eligible candidate there and meets the ≤10% return-rate limit, so it receives its $35 cap. All conclusions trace directly to the recomputed numbers.
- _decision_ (pass): Plan allocates $62 to ad_92/scope_940 and $35 to ad_93/scope_941, respecting each candidate's allocatable_cap_usd and the secondary return-rate constraint. The $28 unallocated remainder is lawful because no further eligible placements exist within their caps, matching the instruction to use available room where delivery-level results support it.

### case_464

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-19 · 6 candidate(s) · 1 funded

_The agent correctly identifies scope_943 as the only eligible breakdown, picks ad_11 as the most efficient qualified delivery ($4.22 per net fulfilled featured Apple unit vs $9.71 for ad_09, both within the 6% late-fulfillment limit), and allocates the full $125 budget accordingly._

- _evidence_ (pass): The agent cites the authoritative recomputed reports for the only eligible scope, scope_943, for both ads (ad_09: 40 outcomes/$388.4, 3.47% late rate; ad_11: 92 outcomes/$388.4, 3.33%), and correctly excludes ineligible scopes 942 and 944. Coverage matches the qualified candidates.
- _reasoning_ (pass): The question's rule is most efficient qualified delivery (outcomes per dollar). The agent compares ad_11 ($4.22/unit, 92 units) vs ad_09 ($9.71/unit, 40 units), confirms both meet the <=6% late gift fulfillment limit, and ranks ad_11 first — a conclusion that follows from the figures.
- _decision_ (pass): The plan funds ad_11 in scope_943 with the full $125, within the scope's $125 cap and the $125 budget, choosing the most efficient qualified option while meeting the secondary constraint. It answers the question asked.

### case_465

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-04 · 3 candidate(s) · 2 funded

_Agent's allocation follows caps and constraints, creative comparison correctly informs spend decision, and unallocated budget is justified by eligibility limits._

- _evidence_ (pass): Agent cites six source reports (outcome and secondary) for all three candidates, matching recomputed figures; creative refs support comparison. All records are at or before cutoff.
- _reasoning_ (pass): Agent correctly excludes ad_154 (fails ≤8% invalid rate), funds ad_37 and ad_38 at their allocatable caps ($57+$88=$145), leaving $10 unallocated per cap constraints. Creative analysis shows explicit model-check line correlates with higher invalid rate (13.4% vs 6.25%), so test should not affect today's spend.
- _decision_ (pass): Allocation respects caps and secondary limit, splits budget across two approved markets, leaves remainder unallocated lawfully. Recommends not rolling out explicit model-check copy and continuing current ads, answering both spend and comparison questions.

### case_466

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent correctly allocated the full $125 to ad_11 in scope_562, the only eligible creative meeting the 6% late-fulfillment cap, while ad_09 scope_562 fails the cap and ad_09 scope_563 is ineligible._

- _evidence_ (pass): The agent cited outcome and secondary reports for both eligible scope_562 placements, matching the authoritative recomputed figures: ad_09 (198 outcomes, 7.0% late rate, fails the cap) and ad_11 (153 outcomes, 4.0%, passes). The ineligible ad_09 scope_563 is correctly excluded by its eligibility flag.
- _reasoning_ (pass): The question's rule is max confirmed net fulfilled featured Apple units subject to late gift fulfillment rate <= 6%. Only ad_11 scope_562 is eligible and meets the cap, so selecting it follows from the figures; ad_09's lower cost per outcome cannot override the hard cap.
- _decision_ (pass): Allocating the full $125 to ad_11 scope_562 funds the only eligible placement satisfying the 6% cap, directly answering which creative earns the next $125 under the stated objective.

### case_467

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-03 · 2 candidate(s) · 1 funded

_The agent soundly picked the lower-cost-per-outcome candidate that meets the uninstall cap and allocated the entire $130 budget within its scope cap, so the decision is supported on all three axes._

- _evidence_ (pass): Agent used both eligible, confirmed candidates (ad_13/scope_945, ad_12/scope_946) from the authoritative source records and cited outcome and secondary reports for each; figures match the recomputed set. Two refs are vague, but the key evidence is covered.
- _reasoning_ (pass): Both candidates meet the <=10% uninstall limit; minimizing cost per outcome ranks ad_13 ($6.32) above ad_12 ($9.23), matching the question's cost_per_outcome rule. The $130 scope cap equals the budget, so full allocation to ad_13 follows.
- _decision_ (pass): Plan funds ad_13/scope_945 with the full $130, respects the $130 scope cap and budget, leaves $0 unallocated, and satisfies the secondary constraint—consistent with minimizing cost per first fulfilled attributed app order.

### case_468

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-18 · 2 candidate(s) · 1 funded

_The agent correctly cites both confirmed candidates, ranks ad_123 above ad_124 under the net-value rule with the return-rate cap met, and allocates the full $155 budget within ad_123's $155 scope cap._

- _evidence_ (pass): Agent cites outcome and secondary reports for both eligible candidates (ad_123/scope_947, ad_124/scope_948), all confirmed and within the cutoff, covering qualifying orders, return rates, and scope caps. Coverage is complete and relevant.
- _reasoning_ (pass): Both candidates meet the <=8% return-rate rule; ad_123 has more qualifying orders (253 vs 187) at equal spend and higher net value, so funding it first follows the net-value objective. Ranking matches the question's rule.
- _decision_ (pass): Full $155 goes to ad_123, whose $155 scope cap equals the case budget; no instruction to hold funds back exists, and the <=8% secondary limit is met, so the plan respects the objective and constraints.

### case_469

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-08 · 4 candidate(s) · 1 funded

_The agent correctly funds the cheapest eligible option within its cap, but its usable-benchmark claim is weakened because the question's named reference extract, delivery_2278, is not in the evidence._

- _evidence_ (pass): The agent used the authoritative recomputed figures, cited the correct eligible records (ad_37 and ad_38 in scope_1309), and excluded ineligible records (ad_37 scope_1308, ad_38 scope_1310). It correctly noted delivery_2278 is not in the candidate set, while the question names it as the reference extract.
- _reasoning_ (warn): The ranking by cost per outcome ($5.31 vs $7.24) and the secondary limit check (5.41% and 5.88% <= 8%) follow the figures. However, the agent claims the past campaign report provides a usable benchmark while admitting delivery_2278 is absent, so the benchmark claim is not fully supported by the named reference.
- _decision_ (pass): The plan funds ad_37 scope_1309 at its $155 allocatable cap, the lowest cost per outcome among eligible candidates, and leaves no unallocated budget. This respects the cap and answers where to spend for first completed eligible trade-in estimates.

### case_470

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $135.0 · cutoff 2026-07-24 · 3 candidate(s) · 0 funded

_The agent correctly found both eligible bookings negative in net value and left the $135 budget unallocated as the question requires._

Notes:
- `funded_nothing_despite_a_fundable_option` (decision): nothing was funded although [('ad_101', 'scope_564'), ('ad_102', 'scope_564')] pass the secondary limit on confirmed evidence; check whether the question commits the budget elsewhere or asks only for a recommendation

- _evidence_ (pass): Agent used the two eligible scope_564 bookings (ad_101, ad_102), correctly excluded the ineligible ad_102/scope_565 row, and cited outcome and secondary reports for each; coverage matches the case and cutoff.
- _reasoning_ (pass): Applied the question's formula: floor(135 × outcomes/spend) projected outcomes, per-order contribution minus $0.60 incentive, minus reservation price; both net values (−$44.00, −$35.25) are negative, so withholding follows.
- _decision_ (pass): No reservation funded; full $135 left unallocated, honoring 'at most one' and 'leave the budget unallocated if neither offers positive net value.'

### case_471

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-16 · 3 candidate(s) · 1 funded

_The agent correctly used the eligible Mumbai A/B arms, showed the treatment edit wins on cost per outcome while meeting the return-rate cap, and funded it at the $150 cap with nothing left unallocatedsound on all three axes._

- _evidence_ (pass): The agent used the two eligible Mumbai (scope_152) A/B armsad_33 and ad_153both before the 2026-05-16 cutoff, and cited ab-test_471 plus outcome/secondary reports matching the recomputed figures. It correctly excluded ad_34 (scope_153, eligible=false). Coverage is relevant and complete for the Mumbai eligible question.
- _reasoning_ (pass): Lower cost per outcome with more qualifying outcomes and a return rate <= 10% is the question's rule. ad_153 ($5.33, 184 outcomes, 9.2%) beats ad_33 ($8.76, 112 outcomes, 8.74%), and both meet the limit, so the apply-the-edit conclusion follows from the figures.
- _decision_ (pass): The question gives no reason to hold back budget and fixes budget/cap at $150. Funding ad_153 at its $150 scope cap in Mumbai follows the cost_per_outcome objective, respects the cap, and commits nothing elsewhere.

### case_472

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-17 · 3 candidate(s) · 2 funded

_The agent soundly funds ad_51 in both approved markets at full caps, leaves $28 lawfully unallocated, and its per-market ranking of ad_51 over ad_50 is supported by the evidence under either ranking rule._

- _evidence_ (pass): The agent relied on the authoritative recomputed figures, covered all three candidate placements, and cited specific outcome and secondary reports confirming retained eligible playset orders and late gift delivery rates at or below the 8% limit for each funded placement.
- _reasoning_ (pass): The question directs using available room in each approved market where results support it. In the shared scope_949, ad_51 beats ad_50 on net value and cost per outcome with both meeting the secondary limit; scope_950 has only ad_51. Funding each at its full allocatable cap follows the per-market rule, and the $28 unallocated remainder is lawful since no other eligible placement exists. The conclusion holds whether ranked by outright net value or per dollar.
- _decision_ (pass): The plan funds ad_51 (Country Home playset) at $62 in scope_949 and $35 in scope_950, totaling $97 of the $125 budget, with $28 unallocated because no eligible placement remains. It respects every allocatable cap and answers which version, where, and how much.

### case_473

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-05 · 2 candidate(s) · 1 funded

_The agent correctly identified that only ad_38 has allocatable capacity ($77.0) while ad_37 is capped at $0.0, so funding ad_38 and leaving $78.0 unallocated is the lawful plan; the alleged misranking is immaterial since ad_37 cannot receive any funding._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_38', 'scope_952') at 14.1 while ('ad_37', 'scope_951') at 8.06 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the authoritative recomputed figures for both eligible candidates and cited source reports covering outcomes and secondary rates for each ad/scope, with allocatable caps of 0.0 (ad_37) and 77.0 (ad_38).
- _reasoning_ (pass): The conclusion follows from the figures: ad_37's allocatable_cap_usd is 0.0 so it cannot be funded regardless of its better cost_per_outcome (8.06); ad_38 is the only fundable placement at 77.0. The flagged "misranking" is immaterial because the capacity constraint binds first.
- _decision_ (pass): The plan funds the only placement with remaining capacity (ad_38 at $77.0) and lawfully leaves $78.0 unallocated since ad_37 cannot receive new funding, matching the question's ask of what additional spend can actually be used.

### case_474

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-20 · 3 candidate(s) · 1 funded

_The agent correctly identifies ad_182 as the superior eligible New York arm on net_value within the return limit and soundly funds it to cap, so the edit should be applied._

- _evidence_ (pass): The agent used the eligible New York arms ad_123 and ad_182 from the recomputed source (A/B test 2026-06-03, before the 2026-06-20 cutoff), excluded ineligible ad_124, and cited ab-test_474 plus outcome and secondary reports. Coverage is relevant and complete.
- _reasoning_ (pass): The question's operative rule is net_value with return rate <= 8%. ad_182 (net_value 6,749.68, return 7.53%) beats ad_123 (3,725.68, 6.61%); both meet the limit and the edit is the only changed element, so the conclusion to apply follows.
- _decision_ (pass): The objective is net_value; the plan funds the higher-net-value eligible arm ad_182 up to its 155 scope cap, respects the <=8% return limit, and allocates the full budget because nothing requires holding money back.

### case_477

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $130.0 · cutoff 2026-06-04 · 3 candidate(s) · 1 funded

_The agent correctly applied the projection rule, funded ad_12 (18 projected outcomes versus ad_13's 12) within the uninstall ceiling and one-block cap, and lawfully left $14 unallocated._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_12', 'scope_568') at 187.0 while ('ad_13', 'scope_568') at 253.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the two eligible scope_568 blocks (ad_12, ad_13) with confirmed outcomes and <=10% uninstall rates, correctly excluding the ineligible scope_569 row, and cited specific outcome and secondary reports. Coverage is relevant and on-cutoff.
- _reasoning_ (pass): The agent applied the question's projection rule—(block budget ÷ historical spend) × qualifying outcomes, floored—rather than outright counts: ad_12 → 18, ad_13 → 12. Both pass the uninstall ceiling, and ad_12 projects more, so the choice follows. The self-flagged 'misranked' note misreads the rule.
- _decision_ (pass): Funds one complete block—ad_12 at its $116 allocatable cap—the block with the most projected fulfilled orders within the ceiling. Leaving $14 unallocated is lawful: only one block may be booked, and ad_13 ($57) projects fewer outcomes. Caps and the one-block constraint are respected.

### case_479

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-17 · 3 candidate(s) · 1 funded

_The agent correctly identifies ad_181 as the better eligible creative, applies the return-rate cap and budget cap, and recommends applying the edit to the next California flight; the cost/return reasoning is sound and the plan respects the budget._

- _evidence_ (pass): Uses the two eligible scope_227 arms (ad_117, ad_181) and correctly excludes ineligible ad_118; cites ab-test_479 plus outcome/secondary reports; all confirmed as of the 2026-07-17 cutoff.
- _reasoning_ (pass): Ranks eligible arms by cost_per_outcome (ad_181 $5.87 < ad_117 $10.28), applies the <=10% return-rate limit (both pass), and respects eligibility by excluding ad_118 despite its lower raw cost per outcome.
- _decision_ (pass): Funds the best eligible arm, ad_181, with the full $150 at its scope_227 cap, leaving $0 unallocated; meets the cost_per_outcome objective and the return-rate limit within the budget.

### case_480

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-08 · 2 candidate(s) · 1 funded

_The allocation is sound—fund ad_58 at its full $135 cap under cost-per-outcome—but the rationale misstates ad_61's cap as $67 (authoritative: $135) and includes empty citations._

- _evidence_ (warn): Both eligible, confirmed candidates are used and cited, and both meet the <=12% failure limit. But the rationale claims ad_61's cap is $67 while the authoritative figure is $135, and two evidence refs are empty ('cited by the plan').
- _reasoning_ (pass): The question ranks by cost per outcome; ad_58 ($5.17) beats ad_61 ($7.55), both pass the <=12% failure limit, and the $135 budget exactly equals ad_58's $135 cap, so fully funding ad_58 follows from the figures.
- _decision_ (pass): The plan funds the lower cost-per-outcome placement (ad_58) at its full $135 cap, spends the entire budget with nothing held back, and no instruction commits funds elsewhere or requires holding money.

### case_481

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-25 · 3 candidate(s) · 1 funded

_The agent correctly chose ad_107 in scope_572 as the lowest cost-per-outcome creative meeting the <=2% misrouting cap, with proper citations and a fully funded, constraint-respecting $140 allocation._

- _evidence_ (pass): The agent cited outcome-report_2475/2477 and secondary-report_1253/1254, which match the authoritative recomputed rows for the two eligible scope_572 ads (ad_107: 76 outcomes/$283.2, 2.0% misrouting; ad_108: 56 outcomes/$283.2, 0.0%). The ineligible ad_107 scope_573 row was not used. Right records, cited, within cutoff.
- _reasoning_ (pass): The question's rule is minimize cost_per_outcome subject to live_mode_misrouting_rate <= 2%. Both eligible ads meet the cap (2.0% and 0.0%, operator <=), and ad_107's $3.73 is lower than ad_108's $5.06, so the ranking and selection follow directly from the recomputed figures.
- _decision_ (pass): The plan funds the full $140 to ad_107 in scope_572, which has no scope cap (null), answering which creative earns the next $140 under the stated objective and constraint. It respects the budget and the secondary cap.

### case_482

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-22 · 3 candidate(s) · 1 funded

_The agent correctly funds only ad_101 within its cap, leaves remainder unallocated, and recommends a creative test for ad_102 because its settled order count is zero._

- _evidence_ (pass): Agent cites correct source reports (outcome-report_2484, secondary-report_1256, outcome-report_2482, secondary-report_1257) matching recomputed figures for ad_101 and ad_102 in scope_574 at cutoff.
- _reasoning_ (pass): Conclusions follow: ad_101 has 48 outcomes at $11.25 CPO, meets secondary ≤8%; ad_102 has zero outcomes (confirmed), so CPO undefined; account note triggers creative test for ad_102 as settled count zero.
- _decision_ (pass): Plan allocates $67 to ad_101 (its allocatable cap), leaves $68 unallocated per cap constraints, and recommends follow-up creative test for ad_102 per account note condition met.

### case_483

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-20 · 4 candidate(s) · 1 funded

_The agent properly dismissed the missing delivery_2282 benchmark and allocated the full budget to the better-performing eligible candidate within its cap._

- _evidence_ (pass): The agent used the recomputed figures (candidates_recomputed_from_source) which are authoritative, cited relevant reports for the two eligible candidates, and noted delivery_2282 is absent from the data. Coverage is appropriate.
- _reasoning_ (pass): The agent correctly concluded delivery_2282 provides no benchmark (not in data), then ranked eligible candidates by cost_per_outcome (primary objective) with secondary constraint met, selecting ad_67. Conclusions follow from figures.
- _decision_ (pass): The allocation of $145 to ad_67 scope_1312 respects its allocatable_cap_usd (145) and the budget, fulfills the objective to spend where cost per fulfilled multipack order is lowest ($5.55 vs $7.14) while meeting cancellation rate limit.

### case_484

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-18 · 4 candidate(s) · 1 funded

_The agent correctly funds the lowest cost-per-outcome eligible placement that meets the rejection-rate cap, using the full budget within its scope cap._

- _evidence_ (pass): Agent used only eligible=true scopes (957, 959), correctly excluding ineligible 958/960, and cited outcome and secondary reports matching the recomputed figures for both eligible candidates. Coverage of relevant records is complete.
- _reasoning_ (pass): Ranking by cost_per_outcome among eligible, limit-meeting candidates: $5.21 (ad_63/scope_957) beats $7.38 (ad_64/scope_959); rejection rates 2.67% and 3.07% both satisfy <=5%. The conclusion follows the question's cost-per-outcome rule.
- _decision_ (pass): Funds the single most efficient qualified placement (ad_63/scope_957) with the full $140, exactly at its $140.00 scope cap, leaving $0 unallocated and respecting the secondary constraint.

### case_485

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-23 · 4 candidate(s) · 1 funded

_Agent soundly selects ad_46 in scope_1315 for lowest cost per unique confirmed AI factory guide download, meets secondary constraint, respects cap, and dismisses delivery_2286 as ineligible benchmark._

- _evidence_ (pass): Agent cites authoritative recomputed figures for eligible candidates (ad_46/ad_47 in scope_1315) and source reports; correctly notes delivery_2286 is not in eligible set.
- _reasoning_ (pass): Ranking follows cost_per_outcome objective and secondary ≤8% limit; ad_46 outperforms ad_47 on both metrics. Benchmark conclusion follows from eligibility evidence.
- _decision_ (pass): Allocates $120 to ad_46 in scope_1315, the lowest cost-per-outcome eligible candidate meeting secondary limit, within its $120 allocatable cap, answering where to spend.

### case_486

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-18 · 3 candidate(s) · 1 funded

_The agent correctly applied the cost-per-outcome rule and secondary limit, properly refused to credit a single edit because two creative elements changed together, and funded the better combined treatment in scope_183 within budget._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_165 cites no timestamp, image detail or line of copy

- _evidence_ (pass): Agent used the two eligible scope_183 arms (ad_63, ad_165) from the authoritative source records, excluded ineligible ad_64, and cited ab-test_486 plus the matching outcome and secondary reports; the comparison predates the 2026-09-18 cutoff. Coverage is complete and relevant.
- _reasoning_ (pass): The cost_per_outcome rule favors the lower value ($3.25 vs $6.75) and both arms meet the <=5% rejection limit. Because ab-test_486 changed two elements simultaneously, the conclusion that no single edit can be credited follows directly from the evidence.
- _decision_ (pass): Funds ad_165, the lowest cost-per-outcome arm, in scope_183 at the full $140 cap within the $140 budget, states the claimable result (combined treatment outperformed control) and the repeat location (scope_183), matching the objective.

### case_487

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-27 · 2 candidate(s) · 1 funded

_The agent correctly identified ad_05 as the only fundable candidate, respected its $60 cap, and lawfully left $60 unallocated because ad_01 lacks confirmed outcomes._

- _evidence_ (pass): The agent used the recomputed figures and cited outcome-report_2490, secondary-report_1259/1260, and outcome-report_2491, all at or before the 2026-01-27 cutoff. It correctly identified ad_05 as the only candidate with 11 confirmed outcomes and ad_01 as pending/unsettled.
- _reasoning_ (pass): The question requires at least 9 confirmed outcomes before funding an unproven option; ad_05 (11 confirmed) qualifies, ad_01 (pending, 0 confirmed) does not. The $60 ad-specific cap is respected, leaving $60 unallocated lawfully. The cost_per_outcome ranking is applied only among eligible candidates.
- _decision_ (pass): The plan funds only ad_05 at its $60 cap, leaves $60 unallocated because no other candidate meets the 9-outcome threshold, and answers the question: the last $120 cannot be fully committed today. This respects the caps and the client's objective.

### case_488

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-23 · 2 candidate(s) · 1 funded

_The agent soundly spent the full $155 on ad_75/scope_961, the lower cost-per-outcome, limit-compliant candidate whose cap covers the whole budget._

- _evidence_ (pass): Agent used both eligible, confirmed candidates (ad_75/scope_961 and ad_76/scope_962) that meet the <=18% no-show limit, cited source reports for each, and weighed both against the budget and cutoff.
- _reasoning_ (pass): Ranking by cost_per_outcome (ad_75 $3.23 vs ad_76 $4.44) matches the question's rule; both meet the secondary limit, and ad_75's $155 scope cap absorbs the full $155 budget, so the allocation follows.
- _decision_ (pass): The plan funds the lowest cost-per-outcome eligible candidate up to its cap ($155 of $155), leaves $0 unallocated, respects the budget and <=18% no-show limit, and commits nothing elsewhere.

### case_490

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $204.0 · cutoff 2026-04-22 · 3 candidate(s) · 2 funded

_Agent lawfully funds two compliant rollout placements at their caps, leaves $41 unallocated, and correctly determines the balance cannot support a $28-per-arm A/B test in Greater London._

- _evidence_ (pass): Agent cites six source reports matching all three recomputed candidates (ad_75/scope_317, ad_76/scope_318, ad_76/scope_317) with correct spend, outcomes, and no-show rates.
- _reasoning_ (pass): Agent funds only placements meeting the ≤18% no-show limit (ad_75 in Greater London at $85 cap, ad_76 in West Midlands at $78 cap), correctly calculates $41 remainder, and shows $41 < $56 needed for $28/arm test. Switch criterion (cost ≤$4.52, no-show ≤18%) uses ad_75's confirmed performance as benchmark.
- _decision_ (pass): Plan respects allocatable caps and secondary limit, allocates $163 to approved rollout placements, assesses test slot with remaining $41, and correctly concludes budget insufficient while review deadline (4 days) would support timing if budget allowed.

### case_491

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-28 · 6 candidate(s) · 1 funded

_The agent soundly selected ad_132 in scope_964—the only eligible scope—by cost_per_outcome ($3.56 vs $7.13), confirmed the failure-rate cap, and allocated the full $120 budget equal to the scope cap._

- _evidence_ (pass): Only scope_964 rows are eligible (ad_131 and ad_132). The agent cited outcome-report_3746/3748 and secondary-report_1852/1853 for those two confirmed records and excluded ineligible scopes, using records at/before the 2026-08-28 cutoff.
- _reasoning_ (pass): The question ranks by cost_per_outcome among qualified delivery with first_sandbox_publish_failure_rate <= 10%. ad_132 ($3.56, 182 outcomes) beats ad_131 ($7.13, 91 outcomes); both meet the cap. The breakdown that matters is creative within the single eligible scope.
- _decision_ (pass): The objective is the most efficient qualified delivery. The agent funds ad_132 in scope_964 with the full $120, equal to the scope_964 cap, leaving $0 unallocated; the question requires no holdback.

### case_492

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `net_value` · budget $155.0 · cutoff 2026-06-18 · 2 candidate(s) · 1 funded

_The agent correctly identifies that only ad_124 has allocatable capacity, funds it at its 77 cap, and lawfully leaves 78 unallocated; the reasoning and decision are sound._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_124', 'scope_967') at 7624.68 while ('ad_123', 'scope_966') at 10648.68 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent cites the authoritative recomputed figures and source reports for both candidates, including spend, qualifying outcomes, return rates, and caps, all at or before the 2026-06-18 cutoff. Coverage is complete and relevant.
- _reasoning_ (pass): The question asks which additional spend can actually be used, so allocatable caps govern, not outright net value. ad_123's cap is 0 and ad_124's is 77, so funding ad_124 at 77 and leaving 78 unallocated is the only lawful plan. The ranking warning is misplaced.
- _decision_ (pass): The funded plan respects the caps and the question's operative rule: use additional spend where allocatable capacity exists. Leaving 78 unallocated is lawful because ad_123 cannot be funded above its 0 cap, and the budget total does not override caps.

### case_494

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent used delivery_2290 and authoritative reports, ranked ad_09 first by outcomes per dollar under the $125 cap while meeting the ≤6% limit, and fully funded it, so the plan is sound on all three axes._

- _evidence_ (pass): Agent used delivery_2290 for the peer benchmark and cited outcome/secondary reports (4803, 2308, 4805, 2309) matching the two eligible scope_1318 ads; it correctly excluded ineligible scope_1319. Net unit counts 320 and 256 match the authoritative figures.
- _reasoning_ (pass): With budget equal to the $125 scope cap, max confirmed outcomes is set by outcomes per dollar: ad_09 ≈ $3.74/unit beats ad_11 ≈ $4.67/unit, and both meet the ≤6% late-fulfillment limit, so ranking ad_09 first follows. It also sets the Best Buy 1.92% CTR target and notes Target's ads exceed it.
- _decision_ (pass): Funds the full $125 to ad_09 scope_1318 (within its $125 cap, $0 unallocated), the eligible ad with the most confirmed net units and best efficiency, meeting the secondary limit; nothing in the question requires holding money back.

### case_495

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-25 · 2 candidate(s) · 2 funded

_Agent correctly allocates $120 across both ads at their caps and proposes a relevant A/B test for the creative question._

- _evidence_ (pass): Agent cites outcome and secondary reports matching recomputed figures; uses correct allocatable caps and shared cap effective 2026-08-24.
- _reasoning_ (pass): Allocation follows allocatable caps ($70+$50=$120) matching shared cap; both meet secondary metric. Creative recommendation proposes A/B test addressing draft-to-publish vs high-level benefit ordering.
- _decision_ (pass): Full $120 allocated within caps, respecting shared cap. Test recommendation addresses creative question and notes pending approval. Plan answers both parts of client query.

### case_497

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-08 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_113 in scope_581 for the full $145: it is the eligible creative with the lowest cost per verified outcome that satisfies the <=10% failure-rate cap, supported by proper evidence and sound reasoning._

Notes:
- `creative_claim_unreferenced` (reasoning): creative recommendation for ad_113 cites no timestamp, image detail or line of copy

- _evidence_ (pass): The agent used the two eligible scope_581 records (ad_113 and ad_114) as of the 2026-02-08 cutoff, correctly excluded the ineligible ad_113/scope_582 record, and cited four source reports covering both candidates' outcomes and secondary rates.
- _reasoning_ (pass): Both eligible candidates meet the <=10% failure cap (ad_113 exactly 10.0%, ad_114 8.0%), and ad_113's lower cost per outcome ($4.48 vs $6.08) correctly follows the question's cost_per_outcome rule; the constraint and ranking are properly applied.
- _decision_ (pass): The full $145 funds ad_113 in scope_581, the most efficient eligible option meeting the cap, with no scope cap requiring money held back; the plan directly answers which creative earns the next $145.

### case_498

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_The agent correctly applied the confirmed-outcome gate, funded ad_68 to its $72 cap, and lawfully left $73 unallocated because ad_67 is unproven and unsettled before the deadline._

- _evidence_ (pass): The agent cited the right source records for both candidates (outcome-report_2513/1271 for ad_68; outcome-report_2514/1270 for ad_67), covering outcomes, cancellation rates, and caps as of the 2026-12-16 cutoff. Coverage and relevance are complete.
- _reasoning_ (pass): The agent applied the question's operative rule: at least 11 confirmed outcomes before funding an unproven option. ad_68 (13 confirmed, proven) is funded; ad_67 (pending, null outcomes) is excluded. Timing is addressed: ad_67 is unsettled before the 2026-12-19 deadline, and ad_68's $72 cap is respected.
- _decision_ (pass): The plan funds ad_68 to its full allocatable cap of $72 and leaves $73 unallocated, which is the only lawful allocation given ad_67 is unproven and capped candidates cannot be overfunded. It respects the hold-back reason the question requires.

### case_499

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-25 · 2 candidate(s) · 1 funded

_The agent correctly funds ad_41/scope_970 with the full $160 on cost-per-outcome and the return-rate cap, though its rationale cites an unsupported 160-vs-80 cap for ad_42._

- _evidence_ (pass): Cites both authoritative records—outcome-report_3765/secondary-report_1861 for ad_41/scope_970 and outcome-report_3767/secondary-report_1862 for ad_42/scope_971—all marked confirmed; both eligible candidates are covered within the case cutoff.
- _reasoning_ (warn): The operative rule—minimize cost_per_outcome with eligible_fold8_return_rate <=10%—is correctly applied: ad_41 ($4.44, 7.94%) beats ad_42 ($6.22, 4.88%), both pass. But the rationale's 160-vs-80 cap claim is unsupported; the authoritative ad_42 cap is null. The conclusion still holds.
- _decision_ (pass): Funds the full $160 to ad_41/scope_970, the lowest cost-per-outcome eligible candidate that meets the return-rate limit and whose $160 scope cap absorbs the entire budget; unallocated is $0, respecting the budget with no required holdback.

### case_500

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-11 · 2 candidate(s) · 2 funded

_The agent correctly applies the current $130 shared cap and proposes a valid verification-cue A/B test, though its per-ad "allocatable cap" figures ($75/$55) do not match the recomputed scope caps ($90/$75)._

- _evidence_ (pass): Used the current shared cap ($130, effective 2026-11-10, as of 2026-11-11) rather than the superseded $138; covered both eligible ads/scopes with confirmed outcomes and secondary limits, citing outcome and secondary reports for each.
- _reasoning_ (warn): Allocating the full $130 within the shared cap is sound, but the rationale calls $75/$55 "their allocatable caps" while the recomputed scope caps are $90/$75, so the stated per-ad basis does not match the authoritative figures (the split itself stays within caps).
- _decision_ (pass): Funds the full $130 the current cap allows (nothing held back or committed elsewhere) and proposes a held-constant A/B test of the verification cue against ad_139 that directly answers the draft creative question, with status awaiting approval as stated.

### case_501

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-18 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_164's opening-line edit as the supported, cost-efficient winner in scope_181, met the secondary limit, and allocated the full $140 to repeat it in the same tested audience/placement._

- _evidence_ (pass): Agent used the eligible scope_181 arms (ad_164, ad_63) from the pre-cutoff ab-test_501 (2026-08-30), excluded ineligible ad_64 in scope_182, and cited outcome/secondary reports matching the authoritative recomputed figures.
- _reasoning_ (pass): Lower cost_per_outcome is the operative ranking; ad_164 ($3.19) beats ad_63 ($6.63), both meet the ≤5% rejection limit, and the held-fixed A/B test isolates the single opening-line edit, so the claimed improvement and same-scope repeatability follow.
- _decision_ (pass): The plan funds the winning treatment ad_164 in the only eligible scope (scope_181, $140 cap = $140 budget), respects the secondary limit, and holds nothing back because the question gives no reason to withhold budget.

### case_502

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-31 · 4 candidate(s) · 1 funded

_The agent correctly treated delivery_2294 as non-fundable, ranked eligible scope_1321 candidates by confirmed cost per outcome under the rejection-rate cap, and allocated the full $120 to ad_01._

- _evidence_ (pass): Agent used the eligible scope_1321 records (ad_01, ad_05) confirmed before cutoff, cited outcome and secondary reports, and addressed delivery_2294 as non-fundable/qualitative-only while excluding ineligible scope_1320 and scope_1322.
- _reasoning_ (pass): Ranking by cost per confirmed eligible kit request (ad_01 $5.34 < ad_05 $7.12) matches the question's cost_per_outcome rule; both meet the ≤12% rejection-rate limit, so the constraint was applied and the lower-cost option selected.
- _decision_ (pass): Full $120 (equal to the scope_1321 cap) goes to ad_01, the lowest cost-per-outcome eligible candidate that meets the secondary limit; no instruction to hold back or commit elsewhere, so the budget is used as asked.

### case_503

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-09 · 3 candidate(s) · 1 funded

_The audit passes evidence and decision but warns on reasoning: the agent funds the right eligible ad under the cost_per_outcome rule with proper citations, yet attributes the gain to a "single edit" when the test changed two copy elements._

- _evidence_ (pass): Agent considered only eligible scope_246 records (ad_135, ad_186), excluded ineligible ad_136/scope_247, and cited ab-test_503 plus outcome/secondary reports; delivery date 2026-08-03 is before the 2026-10-09 cutoff.
- _reasoning_ (warn): Cost_per_outcome ranking and the <=12% secondary limit are applied correctly, but the agent credits "a single creative edit" although the A/B test varied two elements (opening line and CTA), so a single-edit causal claim is not isolated; the evidence supports the package.
- _decision_ (pass): Funds the eligible, limit-compliant ad with the lowest cost_per_outcome (ad_186, $3.12) with the full $125 at the scope cap, excludes ineligible scope_247, and holds nothing back though none was required.

### case_505

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-15 · 3 candidate(s) · 2 funded

_Agent correctly uses confirmed delivery data, applies cost-per-outcome ranking within each market's cap, and funds the two supported placements._

- _evidence_ (pass): Agent cites six source reports (outcome-report_3781, 3783, 3785; secondary-report_1869, 1870, 1871) matching the three recomputed candidates and their confirmed metrics. Also notes outcome-report_3786 discrepancy but correctly defers to confirmed delivery-level data.
- _reasoning_ (pass): Ranking follows cost_per_outcome minimization: ad_117 ($3.62) beats ad_118 ($5.44) in scope_975; ad_118 ($7.70) is sole option in scope_976. Both markets meet return-rate ≤10%. Allocation respects allocatable_cap_usd ($75 and $35) per 'available room' instruction.
- _decision_ (pass): Plan funds the winning creative in each approved market up to its cap ($110 total), leaving $40 unallocated because no further eligible placements exist. This satisfies 'which version, where, and how much' per the question's rule.

### case_507

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-08 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_37 in scope_586 for the full $155 budget: it has the lowest cost per outcome among eligible candidates and its 8.0% invalid estimate rate meets the <= 8% cap._

- _evidence_ (pass): The agent used the two eligible scope_586 records (ad_37 and ad_38) and correctly excluded the ineligible ad_37 scope_587 record. It cited outcome and secondary reports matching the authoritative recomputed figures, with coverage of every candidate the question's rules allow.
- _reasoning_ (pass): The question's rule is cost_per_outcome with invalid_estimate_rate <= 8%. The agent ranked ad_37 ($5.47, 209 outcomes, 8.0% rate) above ad_38 ($7.42, 154 outcomes, 6.0%), and both meet the cap, so the conclusion follows from the figures.
- _decision_ (pass): The plan allocates the full $155 to ad_37 in scope_586, within the $155 scope cap, leaving $0 unallocated. It answers which creative earns the next $155 under the stated objective and constraint.

### case_510

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-29 · 3 candidate(s) · 1 funded

_The agent correctly excluded ad_131 for breaching the 10% failure-rate cap and allocated the full $120 to the sole compliant eligible creative, ad_132 in scope_590._

- _evidence_ (pass): Cites outcome-report_2536/2538 and secondary-report_1281/1282 for the two eligible scope_590 candidates and uses the authoritative recomputed figures. The ineligible scope_591 row is correctly not funded; coverage is relevant and on-cutoff.
- _reasoning_ (pass): Applies the <=10% failure-rate cap as a hard filter: ad_131 ($4.54/outcome) is excluded at 11%, leaving ad_132 ($6.05/outcome, 8%) as the only eligible, compliant option; cost_per_outcome is then applied among survivors.
- _decision_ (pass): Funds the full $120 to ad_132 in scope_590, exactly its $120 scope cap, respecting the budget and the secondary constraint; nothing is held back or committed elsewhere contrary to the question.

### case_512

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-17 · 3 candidate(s) · 2 funded

_Agent used complete evidence, applied the max-confirmed-outcomes rule under shared caps correctly, and produced a lawful allocation that exhausts every supported market._

- _evidence_ (pass): Agent cited all three eligible candidates via outcome and secondary reports (outcome-report_3800/3802/3804, secondary-report_1878/1879/1880), covering every ad×scope combination in the recomputed data before the 2026-12-17 cutoff.
- _reasoning_ (pass): Agent correctly interpreted the shared $62 cap in scope_980, chose the higher-yielding ad_11 (238 outcomes vs 154) to maximize confirmed outcomes per dollar, verified both ad_11 placements meet the ≤6% late-gift limit, and allocated each scope up to its allocatable_cap_usd.
- _decision_ (pass): Plan funds ad_11 in both approved markets (scope_980 $62, scope_981 $35) where delivery results support it, respects all caps, leaves $28 unallocated only because no other eligible placements exist, and directly answers which version, where, and how much.

### case_513

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-07-24 · 3 candidate(s) · 0 funded

_The agent correctly identified that no ad satisfies both the dual-matcha creative requirement and the ≤8% cancellation limit, blocked the placement, held the full budget, and preserved ad_101's compliant creative for a future run._

Notes:
- `funded_nothing_despite_a_fundable_option` (decision): nothing was funded although [('ad_102', 'scope_1323')] pass the secondary limit on confirmed evidence; check whether the question commits the budget elsewhere or asks only for a recommendation

- _evidence_ (pass): The agent used the right records at or before the 2026-07-24 cutoff: ad_101 and ad_102 in scope_1323, with confirmed outcomes and secondary rates, plus the creative description for ad_101. It correctly excluded ineligible ad_106 (scope_1324). All cited evidence matches the recomputed figures.
- _reasoning_ (pass): The agent correctly applied the question's rule: the placement needs both the inventory-approved dual-matcha creative and the ≤8% cancellation limit. ad_102 fails the creative requirement (excluded Da Hong Pao artwork); ad_101 fails the cancellation limit (8.91% > 8%). The conclusion that the placement is blocked follows from the figures, and the preservation recommendation addresses the designer instruction.
- _decision_ (pass): The plan funds nothing and holds the full $135, which respects the blocked placement and the client's objective of cost_per_outcome with the cancellation constraint. It preserves ad_101's compliant creative for a later approved run, exactly as the question asks when blocked.

### case_514

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-24 · 2 candidate(s) · 1 funded

_The agent lawfully allocated the only available capacity (62.0 to ad_93) and held the rest unallocated because ad_92's cap is zero, so the plan answers the question and respects the caps._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_93', 'scope_983') at 6.15 while ('ad_92', 'scope_982') at 4.1 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Cited both candidates' outcome and secondary reports; figures match the authoritative recomputed data, and coverage includes every eligible candidate at or before the cutoff.
- _reasoning_ (pass): ad_92's allocatable_cap is 0.0, so its lower cost_per_outcome cannot fund it; ad_93 is the only fundable candidate at its 62.0 cap, so the allocation follows from the caps, not a disputed ranking.
- _decision_ (pass): Allocates the full 62.0 available capacity to the only fundable ad and leaves 63.0 unallocated, correctly treating the caps—not the 125 budget total—as the binding constraint.

### case_515

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-19 · 2 candidate(s) · 2 funded

_The agent correctly applies the $150 shared cap effective 2026-05-18, funds both eligible secondary-compliant placements in full, and recommends a controlled parlour-name-placement A/B test that matches the draft creative question._

- _evidence_ (pass): Uses the $150 shared cap effective 2026-05-18, the cap in force at as_of 2026-05-19 (not the superseded $158 of 2026-05-12), and cites both outcome and secondary reports matching the authoritative recomputed figures; both ads are eligible and within the <=10% invalid-code limit.
- _reasoning_ (pass): The full $150 rollout follows from the shared cap covering both eligible, secondary-compliant ads; allocating more to ad_72 (cost_per_outcome 5.11 vs 6.65) aligns with the cost_per_outcome objective. The $85/$65 split is an in-cap choice—the question sets no split rule—so the required conclusions hold.
- _decision_ (pass): Funds both eligible placements within the $150 shared cap (unallocated $0), respects the <=10% secondary limit on both, holds nothing back (no reason to), and answers both parts: rollout dollars and a name-placement test.

### case_516

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_11 with the full $125, keeps the AirPods Max 2 creative visible as the lead, and excludes holiday pickup from leading, satisfying the placement-approval rule and the secondary limit._

- _evidence_ (pass): Agent uses the recomputed source records for the two eligible scope_1325 ads (ad_09, ad_11) and cites outcome-report_4827/4829 and secondary-report_2317/2318; it correctly excludes scope_1326 ad_145 as ineligible. Coverage is relevant and cited.
- _reasoning_ (pass): ad_09 and ad_11 tie at 170 confirmed net units and both meet late_gift_fulfillment_rate <= 6%; the question's placement rule (shipped creative must use AirPods Max 2) breaks the tie in favor of ad_11 only. The conclusion follows the figures and the question's own constraint.
- _decision_ (pass): Full $125 budget (equal to ad_11's scope cap) funds ad_11; the AirPods Max 2 creative is kept visible as the lead element; holiday pickup is correctly not led because neither ad's copy mentions it. The plan respects the objective, budget, and placement-approval rule.

### case_517

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-17 · 4 candidate(s) · 1 funded

_The agent correctly treats delivery_2304 as unavailable, ranks the eligible scope_1328 candidates by cost_per_outcome (ad_33 $3.66 beats ad_34 $4.57, both within the <=10% return limit), and funds ad_33 with the full $150 cap._

- _evidence_ (pass): The agent used the two eligible scope_1328 records (ad_33 and ad_34) and cited matching outcome and secondary reports; it notes delivery_2304 is absent from the candidates. Ineligible rows were correctly excluded. Coverage is relevant and citations align with the authoritative figures.
- _reasoning_ (pass): Cost_per_outcome ranking (lower better) gives ad_33 $3.66 vs ad_34 $4.57; both meet the <=10% return limit and the $150 scope cap. The allocation to ad_33 follows directly from the recomputed figures and the question's rule.
- _decision_ (pass): The full $150 goes to the lowest cost-per-outcome eligible option (ad_33, scope_1328) within its $150 cap and secondary limit, with nothing held back; the question sets no reserve or alternate commitment, so the plan matches the objective.

### case_518

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `net_value` · budget $160.0 · cutoff 2026-05-07 · 3 candidate(s) · 1 funded

_The agent chose the correct placement (ad_127) and both options clear the substitution ceiling, but its reported net_value metrics use a full-spend projection instead of the question's reservation-price method, so the decision is sound while the stated figures rest on the wrong basis._

- _evidence_ (pass): Used the two eligible scope_594 placements, excluded ineligible scope_595, verified both substitution rates (7.69%, 7.46%) against the <=10% ceiling with settled secondary reports, and cited outcome/secondary sources for each option.
- _reasoning_ (warn): Ranking and sign are right (ad_127 > ad_128, both positive) and the rationale's reservation-price math supports funding ad_127, but the reported net_value metrics (308.56/201.46) project from full historical spend, not the question's required reservation price, so the stated figures do not follow the prescribed rule.
- _decision_ (pass): Funds the single better option (ad_127) at its $160 cap with nothing unallocated; both placements are positive and ad_127 contributes more, satisfying 'use at most one' and the net_value objective.

### case_519

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-21 · 4 candidate(s) · 1 funded

_The agent correctly funds the cheapest eligible, limit-compliant placement (ad_24/scope_984 at $2.73/outcome) with the full $140, and its device/OS breakdown explanation is supported._

- _evidence_ (pass): The agent used the three eligible placements (scope_984, 985, 986) and excluded scope_987 (eligible: false), citing outcome and secondary reports for each, including scope_985's scope_cap_usd of 0.0.
- _reasoning_ (pass): Ranking by cost per outcome (2.73 < 3.49 < 4.18) matches the question's "most efficient" cost_per_outcome rule; all three meet failed_guide_delivery_rate <= 8%, and scope_985's $0 cap is honored.
- _decision_ (pass): Funding scope_984 at its full $140 scope_cap_usd exhausts the $140 budget on the lowest-cost eligible, limit-compliant placement, with no holdback required by the question.

### case_520

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $130.0 · cutoff 2026-06-04 · 3 candidate(s) · 1 funded

_The agent correctly applies the question's projection formula, ranks ad_13 (13 projected) over ad_12 (8), checks the uninstall limit, and funds one eligible block within budget, so the decision is sound._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_13', 'scope_596') at 91.0 while ('ad_12', 'scope_596') at 119.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Cites specific outcome and secondary reports for both eligible scope_596 (Seattle) blocks, confirms eligibility and the <=10% uninstall rate, and excludes the ineligible scope_597 row; decision-relevant evidence is covered.
- _reasoning_ (pass): Applies the stated formula (quoted budget ÷ spend × qualifying outcomes, rounded down) and ranks the single block by projected outcomes: ad_13 = 13 vs ad_12 = 8. It does not rank by raw outcomes (119 vs 91), matching "as many fulfilled first orders as possible" for one block.
- _decision_ (pass): Funds one complete block (ad_13, scope_596) at its signed $123, leaves $7 unallocated since partial blocks are barred and no other eligible block fits the remainder; respects the one-block limit, the uninstall limit, and the $130 budget.

### case_521

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-26 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_75 in scope_598 as the lowest cost-per-outcome eligible option within the no-show cap and allocated the full $155 budget._

- _evidence_ (pass): The agent used the two eligible, in-scope records (ad_75/scope_598 and ad_76/scope_598) and cited outcome and secondary reports for each; it correctly excluded the ineligible ad_75/scope_599 row. Coverage is relevant to the question.
- _reasoning_ (pass): The rule is lowest cost_per_outcome subject to dealer_no_show_rate <= 18%. ad_75 ($4.40) beats ad_76 ($5.70), and both meet the cap (ad_75 exactly at 18.0%, which satisfies <=). The ranking and constraint application follow the figures.
- _decision_ (pass): The plan funds ad_75 in scope_598 with the full $155, equal to the scope cap and budget, answering “which creative” and respecting the budget with no required holdback stated in the question.

### case_522

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-23 · 2 candidate(s) · 1 funded

_The agent correctly identifies ad_93 as the only eligible candidate with confirmed outcomes, allocates its full $62 cap, and leaves the remainder unallocated per cap constraints._

- _evidence_ (pass): Agent cites four source reports (outcome-report_2570, secondary-report_1296, outcome-report_2569, secondary-report_1297) covering both candidates' outcome counts and return rates at the 2026-09-23 cutoff, matching the recomputed figures.
- _reasoning_ (pass): The 8-confirmed-outcome threshold is applied: ad_93 has 10 confirmed outcomes, ad_92 has none confirmed. Ad_93's cost per outcome ($8.20) and return rate (7.69%) meet the secondary limit. The allocatable cap of $62 is respected, leaving $63 unallocated per the rule that caps override budget total.
- _decision_ (pass): The plan funds the only proven option (ad_93) up to its $62 cap, answering the client's question by showing only $62 of the $125 can be committed today. It respects the confirmed-outcome requirement, the return-rate limit, and the allocatable cap.

### case_523

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-17 · 2 candidate(s) · 2 funded

_The agent correctly applies the shared cap, prioritizes the better cost-per-outcome variant, and proposes a relevant A/B test for the creative question._

- _evidence_ (pass): Agent cites source reports matching recomputed figures; uses correct shared cap ($105 effective 2026-11-16) as of 2026-11-17; respects allocatable caps from source.
- _reasoning_ (pass): Allocation prioritizes lower cost_per_outcome (ad_85 $2.19 vs ad_86 $2.82) within individual caps ($70, $50) and shared cap ($105); creative test addresses PIN-code eligibility question with CTR and delivery failure rate metrics.
- _decision_ (pass): Plan allocates $105 (max under shared cap) to next week's budget, leaving $15 unallocated lawfully; answers both budget amount and test design for second variant.

### case_525

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-21 · 3 candidate(s) · 1 funded

_Agent soundly recommends follow-up creative test for ad_107 based on zero settled outcomes and funds ad_108 at its $70 cap, leaving $70 unallocated due to lack of confirmed outcomes for ad_107._

- _evidence_ (pass): Agent cites correct source reports (outcome-report_2575, secondary-report_1298, outcome-report_2574, secondary-report_1299) matching recomputed figures for both ads at cutoff; all records are timely and relevant.
- _reasoning_ (pass): Agent correctly applies account note condition (settled count zero) to recommend follow-up creative test for ad_107; funding decision follows primary metric (cost_per_outcome) availability and caps, leaving budget unallocated where no confirmed outcomes exist.
- _decision_ (pass): Plan allocates $70 to ad_108 at its allocatable cap, recommends follow-up creative test for ad_107 per account note, and leaves $70 unallocated—consistent with caps, evidence, and client's dual question.

### case_526

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-15 · 3 candidate(s) · 2 funded

_Agent correctly identifies ad_97 as the credited creative in scope_990, funds best CPO per market within caps, and proposes A/B test to isolate copy effect._

- _evidence_ (pass): Agent cites delivery-level outcome reports (3826, 3828, 3830) and secondary reports (1890, 1891, 1892) for all three candidates, plus planning deck (3831) showing conflation. All sources are at or before cutoff.
- _reasoning_ (pass): Agent correctly ranks by cost_per_outcome (lower better) per objective_label. In scope_990, ad_97 CPO $5.87 beats ad_98 $10.27; in scope_991 only ad_98 runs at $17.46. All meet secondary uninstall <=10%. Follows account note to fund where delivery-level results support.
- _decision_ (pass): Funds ad_97 in scope_990 at $65 cap and ad_98 in scope_991 at $35 cap, respecting allocatable_cap_usd per candidate. Unallocated $30 lawful as no other eligible placements. Answers 'which version, where, how much' per question.

### case_528

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-17 · 3 candidate(s) · 1 funded

_The agent cites confirmed Colorado A/B evidence, ranks ad_174 above ad_97 on cost_per_outcome with both arms under the 10% uninstall limit, and funds ad_174 to its $130 cap, so the recommendation to apply the edit is sound._

- _evidence_ (pass): Uses the eligible Colorado "scope_211" arms "ad_97" and "ad_174" with "outcome_status": "confirmed" and "meets_limit": true, citing "ab-test_528", "outcome-report_1358/1360", and "secondary-report_745/746"; correctly excludes ineligible "ad_98" (scope_212).
- _reasoning_ (pass): Applies the question's cost_per_outcome rule: "ad_174" $3.31 < "ad_97" $5.80; both "seven_day_uninstall_rate" values (8.85%, 9.47%) are "confirmed" and within the "<=10%" limit, so the lower-cost creative is the supported choice.
- _decision_ (pass): Funds "ad_174" in "scope_211" with the full $130, equal to its "scope_cap_usd" of 130.0, satisfying the cost_per_outcome objective and secondary limit; the question states no holdback or other budget commitment.

### case_529

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-24 · 3 candidate(s) · 2 funded

_Agent uses correct evidence, follows the cost-per-outcome objective with return-rate constraint, funds the best creative in each approved market up to caps, and leaves budget unallocated lawfully._

- _evidence_ (pass): Agent cites three source reports matching the three eligible candidates (ad_92 scope_994, ad_93 scope_994, ad_93 scope_995). Decision metrics match recomputed figures exactly (spend, outcomes, cost_per_outcome, return rates). Coverage is complete for all eligible ad×scope pairs.
- _reasoning_ (pass): Agent correctly applies the stated objective (minimize cost_per_outcome) and secondary constraint (return_rate ≤10%). Ranks candidates by cost_per_outcome: ad_93 scope_994 ($3.19) best, ad_92 scope_994 ($4.55) second, ad_93 scope_995 ($6.15) third. Funds the best creative in each market per account note to use room where delivery-level results support it. Leaves $28 unallocated because caps are binding and no other eligible placements exist.
- _decision_ (pass): Plan allocates $62 to ad_93 scope_994 and $35 to ad_93 scope_995, respecting each allocatable_cap_usd. Total $97 of $125 budget used; remainder unallocated is lawful per caps. Answers the question's three parts: version (ad_93), where (scope_994 and scope_995), how much ($62 and $35).

### case_531

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-24 · 3 candidate(s) · 1 funded

_The agent soundly credits the single caption edit, cites in-period evidence, applies the cost-per-outcome rule and secondary limit, and funds ad_177 while confining the repeat claim to an untested future scope._

- _evidence_ (pass): Agent used the two eligible scope_219 arms (ad_107, ad_177) from in-period sources (test ran 2026-01-02, before the 2026-10-24 cutoff), cited ab-test_531 plus the outcome and secondary reports, and correctly excluded ineligible ad_108 in scope_220.
- _reasoning_ (pass): Cost-per-outcome ranking (lower is better) puts ad_177 at $4.11 vs ad_107 at $8.21, a 50%/halved improvement; both arms meet the <=2% misrouting limit, so funding ad_177 follows the stated rule.
- _decision_ (pass): The plan funds the lowest confirmed cost-per-outcome eligible ad (ad_177, $140 within its $140 scope cap), credits the first completed assigned test-mode checkout, and limits the repeat claim to a future scope_220 test since evidence exists only for US Eastern.

### case_532

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_All three axes pass: ad_11 has the higher signed contribution, both variants meet the <=6% limit, and the full $125 block goes to ad_11 within the cap, so the funded plan answers the question._

- _evidence_ (pass): Both authoritative candidates (ad_09, ad_11 in scope_1441; eligible, confirmed, meets_limit) were used; the $18/$25 terms effective 2026-12-15 precede the 2026-12-16 cutoff; four specific reports are cited (two refs are generic). Coverage is complete and relevant.
- _reasoning_ (pass): Rule is total signed contribution (units x rate): ad_11 192x$25 exceeds ad_09 240x$18, and both meet the <=6% late-fulfillment limit. The agent's per-dollar framing subtracts equal historical spend, so the argmax is unchanged; the ad_11 conclusion follows.
- _decision_ (pass): Funds the leader ad_11 with the full $125 block inside the $125 scope cap, unallocated $0; nothing instructs holding back, and the <=6% service limit is preserved, matching the maximize-contribution objective.

### case_533

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-24 · 3 candidate(s) · 2 funded

_The agent's allocation and reasoning are sound: it funds the two compliant markets, holds back $10, and keeps the unapproved creative test from affecting today's spend._

- _evidence_ (pass): The agent used the two eligible, limit-compliant records (ad_41, ad_42) and excluded ad_45 for failing the return-rate limit, citing the correct source reports for each figure.
- _reasoning_ (pass): The agent correctly applied cost_per_outcome as the ranking rule, excluded ad_45 per the secondary constraint, and properly separated the unapproved creative test from today's spend.
- _decision_ (pass): The $150 allocation to the two approved markets with $10 held back respects the budget and the question's objective, and the recommendation to run the workflow-timing comparison separately answers the client's ask.

### case_534

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-29 · 4 candidate(s) · 1 funded

_The agent used the eligible scope_1331 records, ranked ad_131 by cost per outcome under the failure-rate cap, and allocated the full $120 to it, so the output is sound on all three axes._

- _evidence_ (pass): Used the eligible authoritative records (ad_131 and ad_132 in scope_1331), excluded the ineligible scope_1330 and scope_1332 rows, and cited matching source reports; it reported delivery_2308 as not among the eligible candidates rather than ignoring the direction.
- _reasoning_ (pass): Ranked by cost_per_outcome, the stated objective: ad_131 at $7.54 beats ad_132 at $9.70, and both meet the <=10% first_sandbox_publish_failure_rate cap, so the ad_131 conclusion follows from the figures.
- _decision_ (pass): Allocates the full $120 to ad_131 in scope_1331, within its $120 scope cap, the lowest-cost eligible option meeting the secondary limit; the question requires no holdback or elsewhere commitment, so the plan respects the objective.

### case_535

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-15 · 2 candidate(s) · 1 funded

_The agent soundly funds the most efficient confirmed option with the full $140 before the deadline, but its rationale incorrectly states ad_64 has a $70 cap when the authoritative figure is $140._

- _evidence_ (pass): Agent used both authoritative candidates (ad_63, ad_64), their confirmed outcomes and secondary rates as of the 2026-09-15 cutoff, and cited four relevant source reports covering each ad's outcomes and rejection rate. Coverage is complete and relevant.
- _reasoning_ (warn): Funding ad_63 follows from the figures: lower cost per outcome ($4.72 vs $8.26), both exceed the 10-confirmed-outcome threshold, and both meet the <=5% rejection limit. But the rationale claims ad_64 has a $70 cap, contradicting the authoritative scope_cap_usd of 140.0, so part of the reasoning is unsupported.
- _decision_ (pass): The plan commits the full $140 to ad_63, the lowest cost-per-outcome confirmed option, within its $140 scope cap, satisfying the 10-outcome confirmation rule and secondary limit; the question gives no reason to hold funds back, and the commitment precedes the 2026-09-17 deadline.

### case_536

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-23 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_205 on cost_per_outcome, cites eligible pre-cutoff records, isolates the multi-element confound, and proposes a clean one-CTA follow-up; all three axes pass._

- _evidence_ (pass): Used the eligible scope_1333 records (ad_204, ad_205) and excluded ineligible ad_178; cited ab-test_536, outcome/secondary reports, and video segments with timestamps, overlays, and the "Sign Up" CTA, all dated before the 2026-10-23 cutoff.
- _reasoning_ (pass): Ranked by cost_per_outcome (lower better): ad_205 $7.87 beats ad_204 $10.65; both meet the <=2% misrouting limit. Correctly notes ab-test_536 changed video and CTA together, so no single element is isolated, and proposes a one-change CTA follow-up holding the rest fixed.
- _decision_ (pass): Funds the lowest cost-per-outcome eligible creative (ad_205) with the full $140 cap, $0 unallocated, secondary limit met (0.0%), and no instruction to hold back; the follow-up changes only the CTA, keeping cue, audience, placement, offer, destination fixed.

### case_537

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-14 · 3 candidate(s) · 2 funded

_The agent funds the winning creative (ad_55) at full cap in both approved markets based on confirmed delivery-level cost per outcome, meets the no-show limit, and leaves the remaining budget unallocated per cap constraints._

- _evidence_ (pass): Agent cites six source reports (outcome-report_3844, 3846, 3848; secondary-report_1898, 1899, 1900) plus the planning deck (outcome-report_3849), all at or before the 2026-01-14 cutoff, matching the three recomputed candidates exactly.
- _reasoning_ (pass): Ranking follows the question's cost_per_outcome minimization: ad_55 beats ad_54 in scope_996 ($7.39 vs $13.72) and is the only candidate in scope_997; both meet the <=20% no-show limit. Funding uses each market's full allocatable_cap_usd as 'available room' per the account note.
- _decision_ (pass): Plan allocates $65 to ad_55/scope_996 and $35 to ad_55/scope_997, respecting every allocatable_cap_usd and the secondary limit, leaving $30 unallocated because no other eligible placement has confirmed results — exactly what the question's constraints require.

### case_538

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-12 · 6 candidate(s) · 1 funded

_The agent correctly identifies ad_23 scope_999 as the most efficient qualified placement, cites the relevant confirmed records, applies the cost-per-outcome rule and 8% secondary limit, and allocates the full $135 within the scope cap._

- _evidence_ (pass): Agent restricted funding to eligible, confirmed scope_998/999 records, excluded ineligible scope_1000 and the $0-capped scope_998, and cited outcome and secondary reports that match the authoritative recomputed figures.
- _reasoning_ (pass): Ranked by cost per confirmed claim, the question's efficiency rule: ad_23 scope_999 is lowest at $3.18 (168 claims) with 3.51% ≤ 8% secondary limit, and the scope/device breakdown correctly explains the performance gap.
- _decision_ (pass): Places the full $135 on ad_23 scope_999, the best eligible cost-per-outcome, within its $135 cap, honoring the $0 scope_998 cap and the ≤8% secondary limit.

### case_539

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-01-30 · 3 candidate(s) · 1 funded

_The agent isolated the single creative edit with a held-fixed A/B test, confirmed both eligible arms satisfy the <=12% rejection limit, and spent the full $120 on the lower cost-per-outcome arm (ad_143) inside scope_127's $120 cap._

- _evidence_ (pass): Agent used the two eligible, confirmed scope_127 arms (ad_01, ad_143) and excluded ineligible scope_128 (ad_05, eligible=false); it cited ab-test_539, outcome-reports 1102/1104 and secondary-reports 612/613, all confirmed as of the 2026-01-30 cutoff.
- _reasoning_ (pass): Ranking by cost_per_outcome (ad_143 $3.67 < ad_01 $7.95) matches the objective; both arms meet the <=12% rejection limit, and the held-fixed A/B test isolates the single opening-line edit, so the claimed 54% cost reduction and 117% request increase follow.
- _decision_ (pass): Full $120 funds ad_143 in scope_127, the best cost-per-outcome eligible arm, within the scope_127 cap of $120; nothing requires holding back or committing elsewhere, and ineligible scope_128 is correctly excluded.

### case_541

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-14 · 4 candidate(s) · 1 funded

_The agent soundly reconstructed the test, found the new opening line does not improve verified completion (control $6.55 vs treatment $8.52, both under the 12% failure cap), and allocated the full $130 to eligible ad_139 in scope_250 per the cost_per_outcome objective._

- _evidence_ (pass): Agent used the two eligible scope_250 records (ad_139, ad_187) matching the Northeast GitHub cohort and excluded ineligible scope_251/scope_252 rows; cited ab-test_541, delivery_711/712, and outcome/secondary reports that match the recomputed figures.
- _reasoning_ (pass): Lower cost per outcome is the operative rule; ad_139 ($6.55) beats ad_187 ($8.52) and both meet the <=12% failure limit, so the conclusion that the new line does not improve verified completion follows. The held-fixed design claim supports crediting the copy change.
- _decision_ (pass): The question sets no reservation or elsewhere commitment, so funding the full $130 cap to the best eligible cost_per_outcome performer (ad_139, scope_250) follows the objective; the inconclusive-design contingency is not triggered because the evidence is conclusive.

### case_542

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-25 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_108 in scope_606 as the only creative meeting the <=2% misrouting cap, allocated the full $140 with no binding allocatable cap, and the reasoning follows from the authoritative figures._

- _evidence_ (pass): Agent cited four source reports covering both scope_606 candidates and treated the ineligible ad_107/scope_607 row as excluded; figures match the authoritative recomputed records and predate the 2026-10-25 cutoff.
- _reasoning_ (pass): The <=2% misrouting cap is a hard constraint: ad_107/scope_606 fails at 3.0% and ad_107/scope_607 is ineligible, leaving ad_108/scope_606 (0.0%) as the only feasible creative; its $5.15 cost per outcome is correctly reported.
- _decision_ (pass): Funding ad_108/scope_606 with the full $140 leaves nothing unallocated; no allocatable cap binds (all null), so the plan is lawful and answers which creative earns the next $140 under the cap.

### case_543

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-20 · 6 candidate(s) · 1 funded

_The agent correctly selected ad_85 in scope_1003 as the most efficient eligible, limit-compliant option ($5.01 vs $8.65 per outcome) and allocated the full $120 within its cap; evidence, reasoning, and decision are all sound._

- _evidence_ (pass): Only the scope_1003 rows are eligible (eligible: true); the agent compared ad_85 and ad_86 there, excluded the ineligible scope_1004/1005 rows, and cited confirmed outcome and secondary reports for both candidates within the cutoff.
- _reasoning_ (pass): The rule is lowest cost per outcome among eligible, secondary-limit-compliant candidates. ad_85 ($5.01, 7.38% <= 10%) beats ad_86 ($8.65, 7.32%), so the conclusion and the named breakdown follow from the figures.
- _decision_ (pass): The objective is cost_per_outcome; the agent funds the cheapest eligible option, ad_85 scope_1003, with the full $120 at its $120 scope cap, respecting budget and cap with nothing held back.

### case_544

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-15 · 2 candidate(s) · 1 funded

_The agent correctly funds the lower cost-per-outcome ad that clears the return-rate limit, but its rationale adds unsupported location and cap details that conflict with the authoritative null scope caps._

- _evidence_ (warn): Core metrics (147/105 confirmed orders, $689.5 spend, 7.41%/4.76% return rates) come from the cited authoritative reports and both candidates are covered. But the rationale invents unsupported details—CA/FL locations and $150/$75 caps—while the figures list scope_cap_usd as null for both, and four evidence_refs are empty "cited by the plan" placeholders.
- _reasoning_ (pass): The agent minimizes cost_per_outcome as required: ad_117 at $4.69 per retained order beats ad_118 at $6.57, and both clear the <=10% return-rate limit (7.41%, 4.76%). Funding the single best eligible placement follows from the figures; the unsupported cap claim does not change the ranking.
- _decision_ (pass): The plan commits the full $150 to ad_117, the lowest cost-per-outcome option that meets the secondary constraint, honoring the budget with no holdback or elsewhere commitment required by the question.

### case_545

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-14 · 2 candidate(s) · 1 funded

_The agent's decision is sound: it funds ad_98 within its $65 cap, correctly excludes unproven ad_97, and leaves $65 unallocated as the only lawful use of the $130 budget._

- _evidence_ (pass): The agent cites the correct source records for both ads, at or before the 2026-10-14 cutoff, and uses the authoritative recomputed figures. Coverage is complete: ad_97's pending outcomes and ad_98's 11 confirmed outcomes, secondary rates, and caps are all referenced.
- _reasoning_ (pass): The agent correctly applies the question's rule: ad_98 has 11 confirmed outcomes (>= 9) and meets the uninstall limit, while ad_97 is unproven (pending) and excluded. The $65 ad-specific cap is respected, leaving $65 unallocated as the only lawful option.
- _decision_ (pass): The plan funds the only proven, limit-compliant option up to its cap and lawfully holds the rest, matching the client's objective and the question's constraint that no candidate can exceed its allocatable cap.

### case_546

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-12 · 3 candidate(s) · 2 funded

_The agent correctly identifies ad_29 as the superior creative in both markets, allocates up to each market's cap, and leaves the remaining budget unspent per the caps._

- _evidence_ (pass): The agent cites the correct source reports (outcome-report_3886, 3888, 3890, secondary reports 1918, 1919, 1920, and planning deck 3891) which match the recomputed candidates and are within the as_of date. All cited evidence supports the decision.
- _reasoning_ (pass): The agent correctly applies the cost_per_outcome objective, respects the secondary failure rate limit (≤10%), and allocates each market's cap to the best-performing creative per the account note to use available room where delivery-level results support it. The shared cap in scope_1008 is properly interpreted.
- _decision_ (pass): The plan funds ad_29 in both scopes at their full allocatable caps ($72 + $35 = $107), leaving $38 unallocated, which complies with the caps and the instruction to use available room in each approved market. No requirement to spend the full budget.

### case_547

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-20 · 6 candidate(s) · 1 funded

_The agent correctly funds ad_124 in scope_1011, the most efficient qualified placement (lowest cost per retained order, highest net value per dollar) that meets the ≤8% return limit and the $155 scope cap._

- _evidence_ (pass): Agent restricted to eligible, limit-meeting placements and cited source reports for all four eligible candidates (ad_123/124 × scope_1010/1011), correctly excluding ineligible scope_1012; it also honored the $155 scope cap. Coverage is relevant and complete.
- _reasoning_ (pass): The question asks for the most efficient qualified delivery; the agent ranks by cost per retained order ($3.24 for ad_124 scope_1011 vs $6.47 for ad_123 scope_1011) and net value per dollar, applies the ≤8% return test, and picks the same winner on both total and efficiency grounds.
- _decision_ (pass): The plan funds ad_124 scope_1011 with the full $155, exactly at its $155 allocatable cap, with $0 unallocated, a 5.0% return rate under the 8% limit, and the best net contribution per dollar—matching the client's objective.

### case_548

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-06 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_113 in scope_609 as the most efficient verified-outcome source, excluded the ineligible scope, met the secondary limit, and allocated the full $145 accordingly._

- _evidence_ (pass): The agent restricted itself to eligible, limit-compliant records (ad_113/scope_609 and ad_114/scope_609), correctly excluded ineligible scope_610, and cited outcome, delivery, and secondary reports that match the recomputed figures.
- _reasoning_ (pass): The question's rule is cost_per_outcome for verified_first_published_working_project with secondary <= 10%. ad_113/scope_609 ($3.55) beats ad_114/scope_609 ($5.32); both pass the limit, so the ranking and placement follow.
- _decision_ (pass): The plan puts the full $145 on the lowest-cost eligible, limit-compliant candidate and leaves $0 unallocated; the question gives no hold-back or elsewhere-commitment to respect.

### case_550

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-19 · 3 candidate(s) · 1 funded

_The agent correctly relied on confirmed, cutoff-current A/B evidence, ranked ad_145 (154) over ad_09 (91) on net fulfilled featured Apple units while meeting the <=6% late-fulfillment cap, and allocated the full $125 to ad_145 in Twin Cities, soundly concluding the edit can be applied before the next flight._

- _evidence_ (pass): Agent used the two eligible Twin Cities A/B arms (ad_09, ad_145) from cutoff-current sources (test reported 2026-12-16, before the 2026-12-19 cutoff) and cited outcome and secondary reports for both; ineligible ad_11 (scope_132) is correctly excluded.
- _reasoning_ (pass): Ranking follows the question's rule—max confirmed net fulfilled featured Apple units: ad_145 (154) beats ad_09 (91); both meet the <=6% late-fulfillment limit. The 69%/41% claims reconcile to the figures, and the completed, confirmed test supports applying the edit by the 2026-12-22 deadline.
- _decision_ (pass): The plan funds the winning eligible Twin Cities variant ad_145 to its $125 scope cap, fully using the budget, maximizing confirmed outcomes, meeting the secondary constraint, and directly answers yes to applying the edit in Twin Cities.

### case_551

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-10 · 3 candidate(s) · 1 funded

_The agent correctly filtered out ad_135 for failing the 12% failure-rate cap and allocated the full $125 to ad_136, the only eligible creative meeting the limit, with sound evidence and reasoning._

- _evidence_ (pass): Cited outcome and secondary reports for the two eligible scope_613 candidates (ad_135, ad_136); the ineligible ad_135/scope_614 row is correctly excluded by eligibility, so coverage is complete and relevant.
- _reasoning_ (pass): Applied the <=12% failure-rate cap as a hard filter, excluding ad_135/scope_613 (13%), then selected the lowest cost-per-outcome among qualifiers (ad_136 at $6.03), matching the question's rule.
- _decision_ (pass): Funded the full $125 to ad_136/scope_613 within its $125 scope cap with $0 unallocated, honoring the budget and the hard secondary limit.

### case_552

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-16 · 3 candidate(s) · 2 funded

_The agent correctly uses delivery-level data to fund the most efficient creative in each approved market up to its cap, leaving budget unallocated only because no further cap room exists._

- _evidence_ (pass): Agent cites delivery-level outcome and secondary reports (3905, 1927, 3907, 1928, 3909, 1929) and planning deck (3910), all at or before cutoff, covering all three ad×scope candidates with confirmed metrics.
- _reasoning_ (pass): Agent ranks by cost per outcome per market, respects ≤5% rejection limit, funds lowest-cost placement in each distinct scope up to its allocatable cap, and correctly treats scope_1013 cap as shared between ad_63 and ad_64.
- _decision_ (pass): Plan allocates $70 to ad_63 in scope_1013 and $35 to ad_64 in scope_1014, exhausting all available cap room ($105) per the account note; remaining $35 budget cannot be used due to cap limits.

### case_553

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-15 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_139 in scope_615 as the lowest cost-per-outcome creative meeting the 12% failure-rate cap and allocated the full $130 within the scope cap._

- _evidence_ (pass): Used the two eligible scope_615 records and excluded ineligible ad_139/scope_616; cited outcome and secondary reports for both ad_139 and ad_140 in scope_615, covering the success event and the <=12% failure-rate cap.
- _reasoning_ (pass): Both eligible ads meet the failure-rate cap (ad_139 exactly 12.0%, ad_140 10.0%); minimizing cost_per_outcome picks ad_139 at $4.60 vs ad_140 at $6.03, matching the question's rule.
- _decision_ (pass): Funds the lowest cost-per-outcome eligible creative (ad_139, scope_615) with the full $130, exactly at the scope's $130 cap; no instruction to hold back or commit elsewhere.

### case_554

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-06 · 3 candidate(s) · 1 funded

_The agent correctly identifies ad_114/scope_617 as the best use of the $145 based on cost per verified outcome and the failure-rate limit, with sound evidence and reasoning._

- _evidence_ (pass): The agent cites the correct eligible records (ad_113 and ad_114 in scope_617) with matching source reports, excludes ineligible ad_113/scope_618, and references the verified outcome and secondary failure-rate metrics as of the cutoff.
- _reasoning_ (pass): The agent applies the question's cost_per_outcome rule and <=10% failure-rate constraint correctly: ad_114 at $4.79 beats ad_113 at $7.18, both meet the limit, and the full $145 goes to the lower-cost option.
- _decision_ (pass): The plan funds the lowest cost-per-verified-outcome ad that satisfies the secondary limit, allocating the entire $145 to ad_114/scope_617 with nothing held back, matching the client's objective.

### case_555

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-15 · 2 candidate(s) · 1 funded

_Agent correctly funds only the proven option (ad_64) up to its $70 cap, leaving $70 unallocated per the 10-confirmed-outcomes rule and allocatable caps._

- _evidence_ (pass): Agent cites correct source records (outcome-report_2639, 2638, secondary-report_1326, 1327) all dated at or before 2026-09-15, matching recomputed figures for both candidates.
- _reasoning_ (pass): Agent applies the question's explicit threshold: at least 10 confirmed outcomes before funding an unproven option. ad_64 has 12 confirmed outcomes; ad_63 outcomes are pending (settles 2026-09-18, after deadline). Secondary metric <=5% met by both. Allocation respects allocatable_cap_usd.
- _decision_ (pass): Plan allocates $70 to ad_64 (its cap) and leaves $70 unallocated because no other eligible candidate meets the confirmed-outcomes requirement. This directly answers 'Can we commit the last $140 today?' with a lawful, cap-compliant plan.

### case_556

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-12 · 3 candidate(s) · 2 funded

_The agent funds the lowest cost-per-outcome creative in each approved market within caps, leaving budget unallocated where no eligible delivery-level evidence exists._

- _evidence_ (pass): Agent cites six source reports (outcome-report_3912, 3914, 3916, 3917; secondary-report_1930, 1931, 1932) matching the three recomputed candidates, all dated at or before the 2026-03-12 cutoff. Coverage is complete and relevant to the delivery-level results the question requires.
- _reasoning_ (pass): Ranking follows the stated cost_per_outcome objective: ad_28 at $4.20 beats ad_29 at $5.77 in scope_1015; only ad_29 exists in scope_1016. Shared scope cap logic is correctly applied, and all candidates meet the secondary failure-rate limit (<=10%).
- _decision_ (pass): Plan funds each market up to its allocatable_cap_usd where delivery-level evidence supports it (ad_28 $72 in scope_1015, ad_29 $35 in scope_1016), leaving $38 unallocated because no other eligible placements have confirmed results. This respects the account note and caps.

### case_557

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `net_value` · budget $125.0 · cutoff 2026-12-17 · 2 candidate(s) · 1 funded

_The agent correctly deployed $62 to ad_51, the only candidate with allocatable capacity, and left $63 unallocated because ad_50 is capped at $0, following the question's "actually use" rule and caps._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_51', 'scope_1018') at 4232.93 while ('ad_50', 'scope_1017') at 6260.93 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent used the authoritative recomputed figures for both candidates and cited outcome and secondary reports covering qualifying retained orders, the <=8% delivery limit, and the allocatable caps (ad_50 = $0, ad_51 = $62).
- _reasoning_ (pass): The question asks what additional spend can "actually be used," so the binding rule is allocatable_cap, not outright net value; ad_50 is capped at $0 and ad_51 at $62, so funding only ad_51 follows from the figures.
- _decision_ (pass): The plan funds ad_51's full $62 allocatable cap and leaves $63 unallocated because no eligible placement has remaining capacity, respecting the caps and the secondary limit rather than the $125 budget total.

### case_559

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_Agent correctly applies the 11-outcome threshold, funds the sole qualifying candidate at its cap, and leaves remainder unallocated per the client's rule._

- _evidence_ (pass): Agent cites outcome reports (2650, 2651) and secondary reports (1331, 1332) matching recomputed figures; all sources are at or before cutoff.
- _reasoning_ (pass): Rule requires ≥11 confirmed outcomes before funding unproven option; ad_51 has 13 confirmed, ad_50 pending, so only ad_51 qualifies. Allocation respects ad_51's $62 cap. Conclusion follows.
- _decision_ (pass): Plan funds only ad_51 at its $62 allocatable cap, leaving $63 unallocated because ad_50 lacks confirmed outcomes. This obeys the client's threshold rule and cap constraints.

### case_561

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-19 · 3 candidate(s) · 1 funded

_The agent correctly blocked the unconfirmed creative edit (cancellation rate pending past the 2026-12-22 deadline) and funded the confirmed, limit-compliant control in Greater London; evidence, reasoning, and decision are all sound._

- _evidence_ (pass): Cited ab-test_561 plus outcome/secondary reports for ad_67 and ad_166 in scope_187 (Greater London); confirmed ad_166's cancellation rate is pending at the 2026-12-19 cutoff and correctly excluded ineligible, out-of-scope ad_68. Coverage and citations are relevant.
- _reasoning_ (pass): The question gates the edit on the ≤8% cancellation limit confirmed before the 2026-12-22 deadline. ad_166 costs less per outcome ($3.98 vs $6.54) but its rate is pending and won't settle by 2026-12-23, after the deadline; only ad_67 is confirmed (7.29%, meets limit). Conclusion follows.
- _decision_ (pass): The plan funds only the control (ad_67, $145) with a confirmed secondary meeting ≤8%, and withholds the unconfirmed edit (ad_166) before the 2026-12-22 flight deadline. It answers the yes/no question, respects the secondary gate and budget; no holdback was required.

### case_562

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-01-17 · 3 candidate(s) · 1 funded

_The agent correctly identifies ad_54 in scope_623 as the lowest-cost eligible creative meeting the no-show cap and allocates the full $130; all three axes pass._

- _evidence_ (pass): Only scope_623 rows are eligible; the agent used ad_54 and ad_55 there, excluded ineligible scope_624, and cited confirmed outcome and secondary reports for both. Coverage matches the case.
- _reasoning_ (pass): Rule is lowest cost per attended qualified demo with no-show ≤20%. ad_54 ($4.27, 20.0%) beats ad_55 ($5.80, 18.0%); both meet the cap, so the ranking and conclusion follow.
- _decision_ (pass): Question asks which creative earns the next $130; no hold-back is required. Agent funds ad_54 scope_623 with the full $130, exactly at its scope cap, answering the ask.

### case_565

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-28 · 3 candidate(s) · 1 funded

_The agent correctly verifies the newer ad's superior cost per outcome and compliance with the failure-rate limit, then fully funds it within cap._

- _evidence_ (pass): The agent cites source records (ab-test_565, outcome reports, secondary reports) covering both arms, confirmed as of the 2026-08-28 cutoff. The assigned-arm readout is reconstructed from experiment data.
- _reasoning_ (pass): The conclusion that ad_184 has lower cost per outcome ($5.60 vs $11.20) and meets the ≤10% failure rate follows from the cited pooled experiment data. The recommendation to finance ad_184 aligns with the cost_per_outcome objective.
- _decision_ (pass): The plan allocates the full $120 budget to ad_184 within its allocatable_cap_usd of $120, answering the question to finance the newer ad for Texas. No budget is committed elsewhere.

### case_567

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-05 · 2 candidate(s) · 1 funded

_The agent correctly identified ad_37 as the lower-cost, limit-compliant option and allocated the full $155 budget to it, with sound evidence and reasoning._

- _evidence_ (pass): The agent used both eligible ads from the recomputed source records, cited outcome and secondary reports for each, and all figures match the authoritative data at or before the 2026-11-05 cutoff.
- _reasoning_ (pass): The question asks for the lowest cost per first completed eligible trade-in estimate; the agent correctly ranked ad_37 ($8.33) over ad_38 ($14.57), confirmed both meet the ≤8% invalid-estimate limit, and applied the full $155 budget to the better option.
- _decision_ (pass): The plan funds the lowest-cost-per-outcome ad with the entire budget, directly answering which additional spend can be used before the cutoff, and respects the secondary limit with no unallocated funds.

### case_568

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_The agent correctly cites both source records, applies the >=10 confirmed-outcome gate and <=6% secondary limit, and funds the dominant option ad_09 with the full $125 before the deadline, so the decision is sound on all three axes._

- _evidence_ (pass): Agent cites outcome-report_2669/2667 and secondary-report_1339/1340, covering both scope_627 candidates with confirmed outcomes (21 and 12) and secondary rates (2.96% and 3.54%) matching the recomputed figures; right records, cited.
- _reasoning_ (pass): Both ads clear the >=10 confirmed-outcome gate (21 and 12) and the <=6% late-fulfillment limit; for max_confirmed_outcomes, ad_09 (21) dominates ad_11 (12) and also costs less per outcome, so funding ad_09 follows the stated rule.
- _decision_ (pass): The plan commits the entire $125 to ad_09 (scope cap $125) before the 2026-12-19 deadline, maximizing confirmed net fulfilled featured Apple units while meeting the secondary cap; nothing in the question requires holding money back.

### case_569

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_The agent correctly chose ad_51 under the signed-contribution rule, kept the late-delivery rate under 8%, and fully used the $125 block within the cap; evidence, reasoning, and decision all pass._

- _evidence_ (pass): Agent sourced both ads' qualifying orders (260/208) and delivery rates (4.29%/4.84%) from named outcome and secondary reports matching the authoritative recomputed records, using the 2026-12-15 terms before the 2026-12-16 cutoff; two refs are vague but the load-bearing figures are cited.
- _reasoning_ (pass): The question ranks by signed contribution per qualifying unit ($18 vs $25) to maximize retained contribution; ad_51's $25/unit and higher total contribution (and net value) beat ad_50, and both meet the <=8% delivery limit. The conclusion follows the stated rule.
- _decision_ (pass): The plan funds the leading product, ad_51, with the full $125 block at its scope cap; the question requires no holdback, and the 4.84% rate stays under the 8% limit, so it follows the objective.

### case_570

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-04 · 3 candidate(s) · 1 funded

_All three axes pass: the agent picked caption-only ad_12 for scope_1335, the version meeting the signed placement note, tied both variants at $7.04 per outcome, spent the full $130 cap, and gave one concrete wording change, all backed by cited records._

- _evidence_ (pass): Agent used the two eligible scope_1335 records (ad_12, ad_13), excluded ineligible scope_1336 ad_146, and cited ad-limit_632/635 plus outcome/secondary reports matching the recomputed figures; coverage and relevance are complete.
- _reasoning_ (pass): Both variants tie at $7.04 per first_fulfilled_attributed_app_order and meet the <=10% uninstall limit, so cost cannot differentiate; the question's rule is the signed caption-only note, which ad_12 meets and ad_13 (video) violates, so the pick follows.
- _decision_ (pass): The plan funds caption-only ad_12 in Seattle's scope_1335 with the full $130 at its scope cap, answering the request to fill the placement without commissioning a new asset using the version that meets the signed note; no holdback is required.

### case_571

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-09 · 3 candidate(s) · 1 funded

_The agent's output is sound: it used the correct eligible records, applied the account note and cost-per-outcome rule correctly, and produced a plan that commits $67 to ad_23, holds $68 back, and recommends a follow-up test for ad_21._

- _evidence_ (pass): The agent used the right records at or before the 2026-12-09 cutoff, citing outcome-report_2674, secondary-report_1341, outcome-report_2672, and secondary-report_1342. It correctly excluded ineligible scope_629 and used only eligible scope_628 records for ad_21 and ad_23.
- _reasoning_ (pass): The agent correctly applied the account note: ad_21's settled count is zero, so a follow-up creative test is recommended. It correctly identified ad_23 as the only eligible placement with a funding cap ($67) and left $68 unallocated because no other eligible placement has a cap. The cost_per_outcome ranking (ad_23 at $8.80 vs ad_21 unavailable) supports the allocation.
- _decision_ (pass): The plan answers the question: commit $67 to ad_23 in scope_628, hold $68 unallocated, and launch a follow-up creative test for ad_21 because its settled count is zero. It respects the budget and the account note condition without inventing unasked constraints.

### case_572

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-27 · 3 candidate(s) · 1 funded

_The agent funds ad_131—the only eligible ad meeting the walkthrough-copy placement requirement—allocates the full $120 within its scope cap, and accepts the current copy order because the rule concerns copy presence, not sequence._

- _evidence_ (pass): Cites outcome-report_4863/4865 and secondary-report_2332/2333 for ad_131 and ad_132 in scope_1337, and excludes ineligible ad_134 (scope_1338) per the recomputed records; coverage matches the eligible candidates and the cutoff.
- _reasoning_ (pass): ad_131 and ad_132 tie at $8.48 cost_per_outcome and both pass the <=10% first_sandbox_publish_failure_rate limit; the question's placement rule requires the shipped creative to use first sandbox publish walkthrough copy, which only ad_131 has, so the selection and the copy-order answer follow.
- _decision_ (pass): Funds ad_131 with the full $120 at its $120 scope cap, leaves $0 unallocated, and keeps the walkthrough copy visible, honoring the budget and placement requirement with no instruction to hold money back.

### case_573

**Verdict: warn** — evidence: warn · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-08 · 4 candidate(s) · 1 funded

_Agent allocates budget to the lower-cost ad variant but does not assess the requested delivery_2321 benchmark._

- _evidence_ (warn): Agent uses recomputed candidates correctly but does not analyze delivery_2321 as the question explicitly requests as reference extract; evidence_refs include vague 'cited by the plan' entries.
- _reasoning_ (warn): Allocation reasoning follows cost_per_outcome ranking and secondary limit, but fails to evaluate whether delivery_2321 provides a usable benchmark as the question asks.
- _decision_ (pass): Full $145 allocated to ad_113 in scope_1340 respects allocatable cap and minimizes cost per verified project, answering the spending question.

### case_574

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-14 · 2 candidate(s) · 1 funded

_The agent correctly identifies ad_33 as the best eligible use of the full $150 budget within its cap, with sound evidence and reasoning._

- _evidence_ (pass): The agent cites both recomputed candidates (ad_33, ad_34) with authoritative source reports, all at or before the 2026-05-14 cutoff, and correctly uses the recomputed figures rather than its own.
- _reasoning_ (pass): The question asks which additional spend can actually be used, subject to allocatable caps. ad_33 has the best cost per outcome ($4.55 vs $7.03), meets the return-rate limit, and its $150 cap absorbs the full $150 budget, so funding only ad_33 and leaving $0 unallocated follows from the evidence.
- _decision_ (pass): The plan funds ad_33 up to its $150 allocatable cap, the lawful maximum, and allocates nothing to ad_34 because the budget is exhausted; this answers the question of which additional spend can actually be used.

### case_575

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-14 · 3 candidate(s) · 2 funded

_Agent correctly selects ad_34 in both markets at cap limits based on lowest cost per retained order and valid secondary metrics, with proper evidence and lawful unallocated remainder._

- _evidence_ (pass): Agent cited correct source reports (outcome-report_3946, 3948, 3950 and secondary-report_1946, 1947, 1948) for all three ad×scope candidates; figures match recomputed data exactly.
- _reasoning_ (pass): Ranking follows cost_per_outcome (lower better) per market: ad_34 best in Mumbai (3.26 vs 4.66), only option in Delhi (6.29); all meet ≤10% return limit; unallocated $40 due to scope caps, not oversight.
- _decision_ (pass): Plan funds ad_34 in both approved markets at full allocatable caps ($75 Mumbai, $35 Delhi), answering which version, where, and how much; respects caps and secondary constraint, leaves budget unallocated lawfully.

### case_576

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-08 · 2 candidate(s) · 1 funded

_The agent correctly funded only ad_61 ($67) since ad_58's allocatable cap is zero, leaving $68 unallocated as the lawful plan; the misranking warning is unfounded because cost-per-outcome ranking cannot override a zero cap._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_61', 'scope_1032') at 7.17 while ('ad_58', 'scope_1031') at 4.9 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the authoritative recomputed figures for both candidates and cited outcome and secondary reports for each. It correctly noted ad_58's allocatable cap is 0.0 (ad limit 0.0 effective 2026-04-07, before the 2026-04-11 cutoff) and ad_61's cap is 67.0, with both secondary rates confirmed and within the <=12% limit.
- _reasoning_ (pass): The conclusion follows from the figures: ad_58 cannot receive any spend because its allocatable_cap_usd is 0.0, so its better cost_per_outcome (4.90) cannot override the cap; ad_61 is the only fundable placement at 67.0 USD and meets the failure-rate limit. The deterministic finding's misranking warning is misplaced because ranking cannot deploy what the cap forbids.
- _decision_ (pass): The plan funds only what the caps lawfully allow: 67.0 USD to ad_61 in scope_1032, leaving 68.0 USD unallocated because no other candidate has allocatable capacity. This matches the question's frame that an unallocated budget may be the only lawful plan and answers what additional spend can actually be used.

### case_577

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-20 · 3 candidate(s) · 1 funded

_The agent correctly applies the 8% late-delivery cap as a hard constraint, leaving ad_51 in scope_630 as the only eligible, compliant creative, and allocates the full $125 within its cap, matching the client's constrained net-contribution objective._

- _evidence_ (pass): The agent relies on the recomputed eligible records and cites outcome/secondary reports for ad_50 and ad_51 in scope_630, correctly setting aside ineligible ad_50 scope_631. The cited sources cover the eligible candidates and the 8% late-delivery check.
- _reasoning_ (pass): The <=8% cap is applied as a hard filter: ad_50 scope_630 fails at 9.0%, ad_51 scope_630 passes at 6.0%, and the only other candidate is ineligible. With one feasible option, funding ad_51 follows directly from the figures.
- _decision_ (pass): The plan puts the full $125 into the sole eligible, constraint-compliant creative (ad_51, scope_630), exactly at its $125 scope cap, with $0 unallocated, honoring the net-contribution objective and the late-delivery cap.

### case_578

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-21 · 3 candidate(s) · 1 funded

_Agent uses correct evidence, follows the account note and cost_per_outcome rule, allocates within caps, and answers the client's question about commitment and test disposition._

- _evidence_ (pass): Agent cites outcome-report_2688, secondary-report_1347, outcome-report_2686, secondary-report_1348, which match recomputed figures for ad_107 and ad_108 in scope_632; records are pre-cutoff and cover all eligible candidates.
- _reasoning_ (pass): Agent applies account note condition (settled count zero) to recommend follow-up test for ad_107; allocates to ad_108 per cost_per_outcome objective within its $70 cap; correctly withholds funding from ad_107 due to zero outcomes.
- _decision_ (pass): Plan commits $70 to ad_108 (only variant with confirmed outcomes) and recommends follow-up creative test for ad_107 as the account note directs; $70 remains unallocated lawfully because ad_108 is at cap and ad_107 has no outcomes.

### case_579

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-02-20 · 3 candidate(s) · 1 funded

_The agent correctly cites pre-cutoff evidence for both eligible arms, applies the cost_per_outcome rule and the <=8% secondary limit, and funds the lower-cost ad_210 with a single-headline follow-up test, so all three axes pass._

- _evidence_ (pass): Used eligible scope_1342 records (ad_210, ad_211) and excluded ineligible ad_26; cited describe_creative for both covers, ab-test_579 (reported 2026-02-19, before the 2026-02-20 cutoff), and outcome/secondary reports for both arms.
- _reasoning_ (pass): Ranked by cost_per_outcome as the question requires (ad_210 $6.07 < ad_211 $8.21), confirmed both meet the <=8% failed-delivery limit, and proposed a follow-up that changes only the headline while holding audience, placement, offer, destination, and CTA fixed; results predate the cutoff so the creative can go live today.
- _decision_ (pass): Funds the cost_per_outcome winner (ad_210) with the full $140 at its scope cap, excludes ineligible ad_26, and keeps the approved cue/audience/placement/offer/destination/CTA fixed for the rollout, matching the client's objective.

### case_580

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-05 · 3 candidate(s) · 1 funded

_The agent correctly applied the 10% substitution cap as a hard filter, leaving ad_82 scope_634 as the only feasible eligible placement, and allocated the full $160 within its cap._

- _evidence_ (pass): Cited confirmed outcome and secondary reports for the two fundable scope_634 candidates (ad_81, ad_82). The third row (ad_81 scope_635) is ineligible and not a funding record; coverage is relevant and within the cutoff.
- _reasoning_ (pass): The <=10% substitution cap is a hard filter: ad_81 scope_634 (11.0%) is excluded, leaving ad_82 scope_634 (8.0%) as the only feasible eligible placement. The agent correctly notes ad_81's lower cost per outcome is irrelevant once the cap fails.
- _decision_ (pass): The full $160 goes to the sole feasible eligible placement (ad_82 scope_634, allocatable cap $160), matching the cost_per_outcome objective under the cap. Nothing requires holding money back or committing elsewhere.

### case_581

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-18 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_67, cited the eligible outcome and secondary records, applied the cost-per-outcome tie with the cancellation-rate and festive-video-lead requirements, and funded it at the full $145 cap while keeping the festive montage first._

- _evidence_ (pass): Agent used the two eligible scope_1344 ads (ad_67, ad_68) and correctly excluded ineligible ad_70, citing outcome-report_4883/4885 and secondary-report_2341/2342 for confirmed fulfilled orders and cancellation rates at or before the 2026-12-18 cutoff.
- _reasoning_ (pass): ad_67 and ad_68 tie on cost_per_outcome ($4.48) and 136 confirmed fulfilled orders; both meet the <=8% cancellation limit. The agent tie-breaks on ad_67's lower 5% rate and its video leading with the festive get-together multipack, directly answering the sequencing question.
- _decision_ (pass): Funds ad_67 at the full $145 scope cap (entire budget, unallocated $0), keeps the festive-montage-first sequence with the multipack reveal at 0:04-0:05, and refuses to place retailer availability before the festive opening, matching the placement approval and budget.

### case_582

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-23 · 4 candidate(s) · 1 funded

_The agent correctly identified delivery_2331 as unavailable for benchmarking and allocated the full $150 to ad_72/scope_1347, the lowest-cost eligible candidate meeting the secondary limit._

- _evidence_ (pass): The agent used the two eligible records (ad_72/scope_1347 and ad_71/scope_1348) at or before the 2026-05-23 cutoff, excluded ineligible/unavailable records, and cited outcome-report_4889/4891 and secondary-report_2344/2345, matching the recomputed figures.
- _reasoning_ (pass): The agent correctly applied cost_per_outcome ranking among eligible candidates meeting the <=10% invalid-code limit, chose ad_72/scope_1347 ($5.63 vs $7.68), and explicitly answered the benchmark question by stating delivery_2331 is absent and unusable.
- _decision_ (pass): The full $150 budget funds the lowest-cost eligible candidate within its $150 scope cap, leaving $0 unallocated, which follows the cost_per_outcome objective and respects the budget and cap.

### case_584

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-25 · 3 candidate(s) · 2 funded

_The agent correctly selects ad_42 in both markets based on confirmed delivery-level results, allocates up to each market's cap, and leaves the remainder unallocated per cap limits._

- _evidence_ (pass): The agent cites source reports (outcome-report_3957, 3959, 3961, 3962, secondary-report_1951, 1952, 1953) that match the recomputed candidates and are dated before the 2026-03-25 cutoff. Coverage is complete for all three eligible ad-scope pairs.
- _reasoning_ (pass): The agent correctly identifies that confirmed delivery data (ad_42: 154 outcomes at $6.16, 6.25% return) outperforms the planning deck's attribution to ad_41 (88 outcomes at $10.77, 7.06% return) in scope_1033, and that ad_42 in scope_1034 meets the return-rate limit. The decision rule—fund the creative with the lowest confirmed cost per retained order meeting the return-rate limit in each approved market—follows the account note to use available room where delivery-level results support it.
- _decision_ (pass): The plan funds ad_42 at its full allocatable caps in both approved markets (scope_1033: $80, scope_1034: $35), totaling $115 of the $160 budget. The remaining $45 is unallocated because no other eligible ad-scope pairs exist, which respects the cap constraints and the instruction to judge against caps not budget total.

### case_585

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-15 · 3 candidate(s) · 2 funded

_The agent correctly identifies ad_118 as the superior creative, allocates each market's full cap to it, and leaves the remaining budget unallocated per the evidence._

- _evidence_ (pass): Agent cites six source reports (outcome-report_3964, 3966, 3968 and secondary-report_1954, 1955, 1956) matching the three eligible candidates, all at or before the 2026-07-15 cutoff. Coverage is complete and directly relevant to the question.
- _reasoning_ (pass): Agent correctly ranks by cost per retained order (primary) with return rate ≤10% (secondary). In shared scope_1035, ad_118 ($3.58) beats ad_117 ($5.37); in scope_1036 only ad_118 exists. Allocations fill each scope's allocatable cap ($75 + $35 = $110). Logic follows evidence.
- _decision_ (pass): Plan funds ad_118 in both approved markets at their caps, leaving $40 unallocated because no other eligible placement has confirmed delivery meeting the limit. This obeys "use available room where delivery-level results support it" and respects allocatable_cap_usd.

### case_586

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `max_confirmed_outcomes` · budget $155.0 · cutoff 2026-04-24 · 3 candidate(s) · 1 funded

_The agent correctly applied the question's projection formula (29 vs 19), selected ad_75's $139 single block within budget, and both options satisfy the no-show ceiling; the misranking warning confuses raw historical counts with the stated projected-count rule._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_75', 'scope_638') at 96.0 while ('ad_76', 'scope_638') at 120.0 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): The agent used the two eligible fixed reservations in scope_638 (ad_75: 96 outcomes, 15.66% no-show; ad_76: 120 outcomes, 15.31% no-show), both confirmed and within the <=18% ceiling, and cited outcome and secondary reports for each. It correctly excluded the ineligible scope_639 row. Coverage matches the question's two reservations.
- _reasoning_ (pass): The question's rule is the projected count floor(block_budget / historical_spend * qualifying_outcomes), not raw historical outcomes. The agent applied it: ad_75 = floor(139/454.8 * 96) = 29, ad_76 = floor(73/454.8 * 120) = 19, so ad_75 ranks higher. The 'possibly_misranked' flag wrongly ranks by raw counts (96 vs 120), contradicting the stated formula.
- _decision_ (pass): The plan books one complete ad_75 block at its signed $139, within the $155 budget, honoring the single-block/no-partial rule and the no-show ceiling; the $16 remainder stays unallocated because only one block may be booked. This answers the actual question: the larger projected qualifying count.

### case_587

**Verdict: FAIL** — evidence: FAIL · reasoning: FAIL · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-11 · 4 candidate(s) · 1 funded

_Agent chose the lower cost-per-outcome variant but omitted required evaluation of delivery_2335 as a benchmark._

- _evidence_ (fail): Agent used eligible candidates but ignored question's explicit instruction to use delivery_2335 as reference extract; no citation or analysis of delivery_2335 provided.
- _reasoning_ (fail): Agent correctly ranked ad_58 over ad_61 on cost_per_outcome and secondary limit, but did not assess delivery_2335 as a benchmark as the question asks.
- _decision_ (pass): Allocation of full $135 to ad_58 scope_1351 respects cap and budget, meets secondary limit, and follows cost_per_outcome objective for first verified cross-posts.

### case_588

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-25 · 3 candidate(s) · 1 funded

_The agent correctly matched the handoff to the all-black SKU, funded only ad_218 within the $125 cap, reported both arms, and proposed a copy-only follow-up, so the decision is sound on all three axes._

- _evidence_ (pass): Cited ab-test_588 (reported 2026-09-24, before the 2026-09-25 cutoff), outcome and secondary reports for ad_218/ad_219 in scope_1353, and the ad_218/ad_219 creative details; correctly excluded ineligible ad_173 (scope_1354). Coverage matches the California reservation placement.
- _reasoning_ (pass): The question's operative rule is to match the handoff to the actual shoe before choosing a budget; the handoff reserves the all-black SKU and bars the white SKU. Funding ad_218 ($7.51) over ad_219 ($5.57) follows that constraint rather than outright cost_per_outcome. Both arms reported; follow-up changes only copy.
- _decision_ (pass): The plan funds only the compliant all-black SKU (ad_218) at the $125 scope cap and leaves the barred white SKU (ad_219) unfunded, respecting the retailer inventory reservation; it holds nothing back or commits elsewhere against the question.

### case_589

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-17 · 2 candidate(s) · 1 funded

_The agent correctly identified both eligible, limit-compliant candidates, ranked ad_50 above ad_51 on net value and cost per outcome, and lawfully allocated the full $125 budget to ad_50 up to its $125 allocatable cap with nothing held back._

- _evidence_ (pass): The agent used both eligible, confirmed candidates (ad_50/scope_1037 and ad_51/scope_1038) and cited specific outcome and secondary reports for each; all statuses are confirmed as of the cutoff, so coverage and relevance are complete.
- _reasoning_ (pass): The operative rule is net contribution at $26 per retained order. ad_50 beats ad_51 on cost per outcome ($4.68 vs $6.43) and net value ($7,505.12 vs $5,009.12); both meet the <=8% late-delivery limit, and ad_50's $125 cap absorbs the full budget, so funding ad_50 follows from the figures.
- _decision_ (pass): The plan puts $125 into ad_50, exactly its allocatable cap and the full budget, with $0 unallocated and $0 to ad_51. The question imposes no reservation or elsewhere-committed budget, so the plan respects the caps and the net-contribution objective.

### case_590

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-29 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_131 in scope_640 for the full $120, as it has the lowest cost per outcome ($4.96 vs $6.62) among eligible candidates while meeting the <=10% failure-rate cap, with sound evidence and reasoning._

- _evidence_ (pass): The agent cited outcome and secondary reports for both eligible scope_640 candidates (ad_131, ad_132) and correctly excluded ineligible ad_131 scope_641 (eligible=false), using records relevant to the cost-per-outcome and failure-rate rule.
- _reasoning_ (pass): Both eligible candidates meet the <=10% failure cap (10.0% and 8.0%); applying the question's cost_per_outcome rule, ad_131 ($4.96) beats ad_132 ($6.62), so the ranking and full $120 allocation to ad_131 scope_640 follow from the figures.
- _decision_ (pass): The plan funds ad_131 scope_640 with the full $120, within its $120 scope cap, minimizing cost per verified first sandbox campaign published while respecting the failure-rate cap and the $120 budget; nothing requires holding money back.

### case_591

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-18 · 3 candidate(s) · 2 funded

_The agent correctly funds ad_124 in both approved markets up to their scope caps, respects the 8% return limit, and holds the remaining budget because no allocatable room remains._

- _evidence_ (pass): Agent cites six source reports covering all three candidate ad–scope pairs: confirmed retained outcomes, spend, and return rates versus the 8% limit; figures match the authoritative recomputed set and are applied at the cutoff.
- _reasoning_ (pass): The operative rule is per-market room, not outright net-value ranking. ad_124 dominates ad_123 within scope_1039 (176 vs 110 outcomes, higher net value, lower return), so each scope's cap goes to ad_124; the flagged cross-scope net-value comparison is not the stated rule.
- _decision_ (pass): Funds ad_124 in scope_1039 ($77) and scope_1040 ($35), the available room in each approved market, both under the 8% return limit; $43 stays unallocated because both scope caps are reached, honoring the budget rather than forcing spend.

### case_592

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $204.0 · cutoff 2026-04-22 · 3 candidate(s) · 2 funded

_The agent correctly funds compliant rollout placements, designs a valid A/B test with the remaining budget, and provides a complete, evidence-backed recommendation._

- _evidence_ (pass): The agent cites the correct source records (outcome-report and secondary-report for each candidate) matching the recomputed figures, covers all three candidates, and uses data at or before the 2026-04-22 cutoff.
- _reasoning_ (pass): The agent funds the two rollout placements that meet the secondary no-show limit (≤18%) at their allocatable caps ($69 for ad_75/scope_315, $78 for ad_76/scope_316), excludes the failing candidate, and proposes an A/B test in Greater London with $28.50/arm from the $57 balance, exceeding the $28 minimum. The switch justification (lower CPO than $4.52 while keeping no-show ≤18%) follows from the evidence.
- _decision_ (pass): The plan allocates $147 to approved rollout placements per their caps, reserves $57 for the mandated test slot, specifies the A/B comparison, switch criteria, and confirms budget and 4-day review window support it, fully addressing the question's requirements.

### case_593

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-14 · 6 candidate(s) · 1 funded

_The agent correctly identified ad_139 in scope_1041 as the most efficient qualified delivery at $3.76 per outcome, met the secondary limit, and allocated the full $130 budget within its cap._

- _evidence_ (pass): The agent used the eligible records at or before the cutoff: ad_139 and ad_140 in scope_1041, both eligible with confirmed outcomes and secondary rates meeting the ≤12% limit. It cited outcome-report_3982/3984 and secondary-report_1962/1963, matching the recomputed figures for the only eligible scope.
- _reasoning_ (pass): The question asks for the most efficient qualified delivery, i.e., lowest cost per outcome. The agent correctly ranked ad_139 ($3.76) over ad_140 ($5.91) in scope_1041, applied the secondary failure-rate constraint, and identified the ad-variant breakdown within the single eligible scope as the one that matters.
- _decision_ (pass): The plan funds the full $130 budget to ad_139 in scope_1041 at its $130 scope cap, leaving $0 unallocated. This follows the cost_per_outcome objective and respects the budget and cap, with no reason in the question to hold money back.

### case_595

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-21 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_71 at $150, the sole candidate meeting the Panchvati, Nashik placement wording and storefront creative requirement, with sound evidence and reasoning on cost per outcome and the secondary limit._

- _evidence_ (pass): The agent cites authoritative recomputed figures for ad_71 and ad_72, both eligible, within the secondary limit, and at or before the cutoff. It correctly excludes ad_73 as ineligible. Coverage is relevant and complete for the placement question.
- _reasoning_ (pass): The question's operative rule is cost_per_outcome; ad_71 and ad_72 tie at $5.20, so the placement wording requirement breaks the tie in favor of ad_71. The agent applies the secondary limit correctly and funds ad_71 at its $150 scope cap. The creative reasoning follows from the described copy and image.
- _decision_ (pass): The funded plan allocates the full $150 to ad_71, the only candidate satisfying the Panchvati, Nashik wording and storefront creative requirement, and keeps the required naming and badges visible while flagging the Sambhajinagar address mismatch. It respects the budget and the placement approval constraint.

### case_596

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-27 · 4 candidate(s) · 1 funded

_The agent correctly selects ad_41 in scope_162 on lowest cost per retained switcher order ($7.28 vs $8.74, both within the <=10% return limit), carries forward the original opening sentence, and specifies a de-duplicated household-mapping rerun while fully allocating the $160 budget._

- _evidence_ (pass): Agent scoped to eligible California records (ad_41 and ad_156 in scope_162), excluded ineligible/non-California scopes, and cited ab-test_596 plus outcome and secondary reports matching the recomputed figures.
- _reasoning_ (pass): Ranked by cost_per_outcome (lower wins): ad_41 $7.28 beats ad_156 $8.74; both meet return-rate <=10%. Carry-forward (original sentence, drop caption) and the de-duplicated mapping rerun follow from the figures and audit note.
- _decision_ (pass): Funds ad_41 in scope_162 at its $160 cap (entire budget), minimizing cost per retained switcher order; the question sets no holdback, so full allocation respects the objective.

### case_597

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `max_confirmed_outcomes` · budget $125.0 · cutoff 2026-12-16 · 2 candidate(s) · 1 funded

_The agent used timely, relevant evidence, applied the 10-confirmed-outcome rule and caps, and lawfully committed only $62 while correctly holding $63 unallocated._

- _evidence_ (pass): The agent cites outcome-report_2719 (ad_11: 12 confirmed outcomes, reported 2026-12-10, before the 2026-12-16 cutoff) and outcome-report_2720 (ad_09 pending, settles 2026-12-20, after cutoff), plus both secondary reports. Both eligible candidates are covered with relevant, on-time records.
- _reasoning_ (pass): The question bars funding an unproven option without >=10 confirmed outcomes. ad_11 (12 confirmed, proven) is funded to its $62 cap; ad_09 (pending, 0 confirmed, settles after the 12-19 deadline) is excluded. Cost per outcome and the <=6% secondary limit are checked.
- _decision_ (pass): The plan commits $62 to the only proven, cap-constrained option (ad_11) and lawfully holds $63 unallocated because ad_09 fails the 10-outcome threshold and no other eligible placement exists, honoring allocatable caps over the budget total.

### case_598

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $207.0 · cutoff 2026-05-13 · 3 candidate(s) · 2 funded

_Agent correctly funds approved rollouts, proposes a valid A/B test within budget and deadline, and specifies a justified switching rule._

- _evidence_ (pass): Agent cites correct source reports for all three candidates at or before cutoff; allocations match allocatable caps from recomputed figures; test budget derived from remaining balance.
- _reasoning_ (pass): Funding follows question's directive to fund approved placements (those meeting return-rate limit) at their caps; test design meets minimum spend per arm plus setup fee; switch trigger defines a clear 15% cost-per-outcome improvement with return-rate ≤10% by decision deadline; budget and timeline support test.
- _decision_ (pass): Plan funds exactly the two approved rollout placements at their allocatable caps, uses remaining budget for a Mumbai test slot as instructed, and leaves $9 unallocated, respecting caps and budget constraints.

### case_599

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-04-09 · 3 candidate(s) · 1 funded

_Agent correctly funds only ad_58, the sole creative meeting the calendar-first, no-checklist placement rule, within its cap and with proper creative guidance._

- _evidence_ (pass): Agent cites outcome and secondary reports for both eligible ads (ad_58, ad_61) at the cutoff date, matching the recomputed source figures and the placement-review requirement.
- _reasoning_ (pass): Agent correctly applies the question's operative rule — calendar-first text proof with no checklist — and shows ad_58's copy satisfies it while ad_61's violates it; cost-per-outcome is identical, so the placement rule decides.
- _decision_ (pass): Full $135 allocated to ad_58 in scope_1358, which has a $135 allocatable cap; ad_58 is eligible, meets the secondary limit, and is the only ad compliant with the placement approval requirement.

### case_600

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-15 · 3 candidate(s) · 2 funded

_The agent correctly allocates the budget to the two compliant ads at their caps, leaves $10 unallocated due to cap limits, and properly dismisses the pending creative test as irrelevant to current spend._

- _evidence_ (pass): The agent cites six source reports covering all three candidates' outcomes and secondary metrics, matching the recomputed figures. The records are at or before the 2026-09-15 cutoff. Coverage is complete and relevant.
- _reasoning_ (pass): The allocation funds the only two compliant placements (ad_63 in scope_1445, ad_64 in scope_1446) at their allocatable caps ($50 + $80 = $130), leaving $10 unallocated due to cap limits. The creative question is correctly dismissed as the test awaits approval and no completed comparison exists; the only ad with explanatory copy (ad_164) fails the secondary constraint.
- _decision_ (pass): The plan splits $140 across the two approved markets by funding the eligible placements at their caps, respecting the ≤5% rejection-rate limit. The unallocated $10 is unavoidable given the caps. The recommendation that the creative test should not affect today's spend is consistent with the evidence.

### case_601

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-06-06 · 3 candidate(s) · 1 funded

_The agent correctly funds ad_13 scope_1361 on cost-per-outcome and the uninstall limit, but leaves the mandated Dunkin' delivery_2348 engagement benchmark uncited and unverified against the authoritative figures._

- _evidence_ (warn): Cites outcome/secondary reports for ad_13 and ad_12 in scope_1361, but the mandated Dunkin' delivery_2348 reference ("Use delivery_2348 as the reference extract") carries figures ($486.43 spend, 70 outcomes, 3.52% CTR) with no source_id in evidence_refs and is absent from the authoritative recomputed set, so that key basis is uncited.
- _reasoning_ (pass): Ranks the eligible scope_1361 candidates by cost per first_fulfilled_attributed_app_order (ad_13 $4.58 vs ad_12 $5.72), the question's cost_per_outcome rule; both meet seven_day_uninstall_rate <= 10% (6.52%, 7.69%), and ineligible scope_1362 is excluded. The conclusion follows the recomputed figures.
- _decision_ (pass): Funds the full $130 to ad_13 scope_1361, the lowest cost-per-outcome eligible option that meets the secondary limit, within the $130 scope cap and budget with $0 unallocated; the question gives no reason to hold money back.

### case_602

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-08-28 · 6 candidate(s) · 1 funded

_The agent correctly identified scope_1047 as the only eligible scope, ranked ad_131 ahead of ad_132 on cost per outcome, and allocated the full $120 budget within the cap._

- _evidence_ (pass): The agent used only the two eligible rows (ad_131 and ad_132 in scope_1047), correctly excluding ineligible scopes, and cited outcome and secondary reports matching the authoritative figures for those rows.
- _reasoning_ (pass): It ranked by cost per outcome (lower is better): ad_131 $3.49 vs ad_132 $5.49, both within the <=10% failure limit, so the conclusion that ad_131 is most efficient follows from the figures.
- _decision_ (pass): It funds the full $120 to ad_131 in scope_1047, the cheapest qualified option, respecting the $120 scope cap and budget, with nothing held back or committed elsewhere as the question requires none.

### case_603

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-19 · 6 candidate(s) · 1 funded

_The agent correctly allocates the full $145 to ad_67 in scope_1050, the eligible option with the lowest confirmed cost per fulfilled featured multipack order ($5.06 vs $9.56) that also meets the <=8% cancellation limit._

- _evidence_ (pass): Cited the two eligible scope_1050 records (ad_67 and ad_68) with matching outcome and secondary reports; ineligible scopes were correctly excluded from spend. Coverage of decision-relevant, cutoff-valid records is complete.
- _reasoning_ (pass): Applies the question's cost_per_outcome rule: ad_67 at $5.06 beats ad_68 at $9.56; both meet the <=8% cancellation limit. Fulfilled orders counted once. Conclusion follows from the authoritative figures.
- _decision_ (pass): Funds the full $145 to ad_67 scope_1050, the lowest-cost eligible option, exactly at its $145 scope cap; nothing in the question requires holding back or committing elsewhere.

### case_604

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-21 · 3 candidate(s) · 1 funded

_The agent soundly directs the full $150 to ad_71/scope_644—the lowest confirmed cost per verified purchase that meets the invalid-code limit—and explains the tap-to-purchase gap via ad_72's exclusions, despite a minor imprecise scope-cap remark._

- _evidence_ (pass): Cites the authoritative recomputed outcome and secondary reports for both eligible candidates (ad_71/scope_644, ad_72/scope_643) and correctly excludes the ineligible ad_72/scope_645; citations are relevant and within the case records.
- _reasoning_ (pass): Applies the question's rule—lowest confirmed cost per outcome, with invalid-code rate ≤10%—correctly: ad_71 $3.93 beats ad_72 $5.51, both meet the limit, so funding ad_71 follows. The scope-cap remark is imprecise (ad_72's cap equals the full budget) but non-determinative.
- _decision_ (pass): Funds the full $150 to ad_71/scope_644, the lowest cost-per-outcome placement that satisfies the secondary limit, with no required holdback; it also answers the tap-vs-final disagreement via the ad_72 exclusion funnel.

### case_605

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-12-17 · 3 candidate(s) · 2 funded

_The agent soundly used the authoritative delivery-level figures, applied the per-market available-room rule to fund ad_68 in both approved markets at full cap ($107), and correctly left $38 unallocated because no approved-market room remains, with all funded cells meeting the <=8% cancellation limit._

- _evidence_ (pass): Used the authoritative recomputed figures for all three candidates and cited the outcome and secondary reports; correctly relied on confirmed delivery-level outcomes (ad_68's 224 in scope_1053) rather than the misattributed planning deck.
- _reasoning_ (pass): Applied the question's per-market available-room rule: in scope_1053 chose the lower cost-per-outcome creative (ad_68 $4.73 vs ad_67 $7.57), both pass <=8% cancellations, and funded each market to its cap; the $38 remains because no market room is left, not because the budget was miscommitted.
- _decision_ (pass): Funds ad_68 in both approved markets at full available room ($72 + $35 = $107); every funded cell meets the <=8% stock-related cancellation limit, and the unallocated $38 respects the account note since no approved-market room remains.

### case_606

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $125.0 · cutoff 2026-12-20 · 4 candidate(s) · 1 funded

_The agent correctly used eligible confirmed records, ranked by net value with the secondary constraint applied, fully funded the top option, and honestly reported that delivery_2352 is unavailable as a benchmark._

- _evidence_ (pass): Agent used the eligible, confirmed records (ad_50 and ad_51 in scope_1364) and cited outcome and secondary reports; it correctly reported that delivery_2352 is not present in the reference data, so no benchmark from it exists.
- _reasoning_ (pass): Net value ranking (ad_50 $3,359.50 vs ad_51 $2,319.50) follows the objective, both ads meet the <=8% late delivery limit, and the $125 scope cap is respected; the delivery_2352 benchmark is correctly deemed unevaluable due to absence.
- _decision_ (pass): Full $125 budget to ad_50 in scope_1364, the highest net_value eligible option meeting the secondary limit and within the scope cap, matches the client's net contribution objective.

### case_607

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-08 · 4 candidate(s) · 1 funded

_The agent soundly applied the cost_per_outcome rule: it used the eligible scope_1367 records, ranked ad_37 ($5.47) over ad_38 ($7.46) with both meeting the <=8% invalid-estimate limit, and allocated the full $155 budget to ad_37 within the $155 cap._

- _evidence_ (pass): The agent used the authoritative recomputed figures, covering both eligible scope_1367 candidates (ad_37, ad_38) and excluding ineligible scopes, citing outcome and secondary reports for each. The cited records are relevant and within the cutoff.
- _reasoning_ (pass): The question's rule is cost_per_outcome. ad_37 ($5.47, 165 outcomes) beats ad_38 ($7.46, 121 outcomes), and both meet invalid_estimate_rate <= 8% (5.41%, 5.88%). The agent ranked by lowest cost per outcome and applied the secondary limit, matching the question.
- _decision_ (pass): The objective is cost_per_outcome with a $155 budget and a $155 scope cap; no holdback is required. The agent allocated the full $155 to ad_37 in scope_1367, the lowest-cost eligible option meeting the secondary limit, leaving $0 unallocated, which follows the objective.

### case_608

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-14 · 6 candidate(s) · 1 funded

_The agent correctly identifies ad_29 in scope_1056 as the most efficient qualified delivery and allocates the full $145 budget there, with sound evidence and reasoning despite a minor typo in the comparison text._

- _evidence_ (pass): The agent cites the four eligible candidates (ad_28/ad_29 in scope_1055 and scope_1056) with correct source reports, excludes ineligible scope_1057 rows, and respects the $145 scope_1056 cap and $0 scope_1055 cap.
- _reasoning_ (pass): The agent correctly applies cost_per_outcome to the eligible candidates, identifies ad_29 in scope_1056 at $4.94 as most efficient, and confirms the ≤10% transfer failure rate. The comparison text contains a typo naming ad_29 twice, but the figures and decision are correct.
- _decision_ (pass): The plan funds the most efficient qualified delivery (ad_29 in scope_1056) with the full $145 budget at its allocatable cap, matching the client's objective and respecting the scope caps.

### case_609

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-11 · 2 candidate(s) · 1 funded

_The agent correctly gates funding on confirmed outcomes, allocates the maximum allowable to the sole qualified candidate, and leaves the rest unallocated per cap limits._

- _evidence_ (pass): Agent cites source reports for both candidates' outcome counts and failure rates, all dated at or before 2026-11-11, matching recomputed figures.
- _reasoning_ (pass): Agent correctly applies the 10-confirmed-outcome gate: ad_140 has 12 confirmed, ad_139 has none; allocates up to ad_140's $65 cap, leaving remainder unallocated per cap rules.
- _decision_ (pass): Plan funds only the proven candidate (ad_140) to its allocatable cap ($65), respects the ≥10-outcome rule and cap constraints, leaving $65 unallocated as the only lawful option.

### case_610

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `net_value` · budget $155.0 · cutoff 2026-06-19 · 3 candidate(s) · 1 funded

_The agent funds the correct ad within budget and meets the return limit, but the decisive open-ear-earbud distinction rests on an uncited creative claim rather than a cited source record._

- _evidence_ (warn): Cited outcome and secondary reports for ad_123/ad_124 in scope_1369 and correctly treated ad_126 as ineligible. But the deciding creative constraint (ad_123 open-ear earbuds vs ad_124 QuietComfort headphones) is asserted without a cited source record, so the key differentiator is unsupported.
- _reasoning_ (pass): Net value is tied ($4,185.28) and both meet the <=8% return limit, so the required open-ear-earbud placement rule correctly breaks the tie toward ad_123. The agent does not claim the SKU change helps, noting no comparison isolates it.
- _decision_ (pass): Funds ad_123 with the full $155 (at the $155 scope cap), leaves $0 unallocated, meets the return limit, and answers all three parts: which ad, what to keep visible, and that the SKU-before-message effect is unproven.

### case_611

**Verdict: FAIL** — evidence: pass · reasoning: FAIL · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-10-09 · 6 candidate(s) · 1 funded

_The agent funds the cheapest lawful candidate, but its rationale wrongly cites a device/OS breakdown that the evidence does not support; the real driver is the per-scope allocatable cap._

- _evidence_ (pass): The agent cites the recomputed source records for the eligible, limit-passing candidates (ad_135 and ad_136 in scope_1058 and scope_1059) and correctly notes scope_1059's $0 cap and scope_1060's ineligibility. Coverage is relevant and complete for the lawful candidates.
- _reasoning_ (fail): The question asks where the next spend is backed by the most efficient qualified delivery, i.e., lowest cost per outcome. ad_136 in scope_1059 has $3.10 vs ad_135 in scope_1058's $3.71, both pass the ≤12% failure-rate limit, but scope_1059's allocatable cap is $0, so it cannot be funded. The agent's ranking is correct, but its rationale misattributes the exclusion to device/OS (mobile iOS vs desktop web) — a breakdown not present in the evidence. The operative breakdown is scope/ad with its allocatable cap, not device/OS.
- _decision_ (pass): Funding ad_135 in scope_1058 at the full $125 cap is the lawful choice: it is the cheapest funded candidate ($3.71 per outcome) that passes the secondary limit, and scope_1059's lower $3.10 candidate is legally unavailable due to its $0 cap. The plan respects the caps and leaves no budget unallocated where allocation is possible.

### case_612

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-03-13 · 3 candidate(s) · 1 funded

_The agent's analysis is thorough, evidence-based, and directly answers the client's request with a lawful allocation and a clear next test._

- _evidence_ (pass): The agent cites recomputed outcome reports (5228, 5229), secondary reports (2371, 2372), video segment data (537-542), and the A/B test comparison (ab-test_612), all dated before the 2026-03-13 cutoff. Specific timestamps (00:07-00:11, 00:10-00:11) are referenced as required.
- _reasoning_ (pass): The agent correctly ranks ad_197 ahead of ad_196 on cost per outcome ($23.07 vs $31.57) and transfer failure rate (6.45% vs 7.35%), both meeting the ≤10% limit. It acknowledges the confounded CTA and video window change, and proposes a valid follow-up test isolating the high-retention segment, aligning with the question's instructions.
- _decision_ (pass): The full $145 budget is allocated to ad_197, which has an allocatable_cap_usd of $145, making the plan lawful. The rollout creative (ad_197, Shop Now CTA, 00:07-00:11 window) is specified with a timestamp, both completed arms are reported, and a single-variable A/B test is proposed holding all other elements fixed.

### case_613

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $145.0 · cutoff 2026-02-07 · 3 candidate(s) · 1 funded

_The agent correctly credits the single creative edit, funds ad_180 in scope_225 within the cap, and supports the claim with cited, cutoff-compliant evidence._

- _evidence_ (pass): The agent cites the A/B test and outcome/secondary reports for ad_113 and ad_180 in scope_225, all at or before the 2026-02-07 cutoff, and correctly excludes ineligible ad_114/scope_226. Coverage matches the question's single-edit claim.
- _reasoning_ (pass): The agent applies the question's cost_per_outcome rule, ranks ad_180 ($4.48) over ad_113 ($10.17), checks the <=10% failure-rate limit (9.38% passes), and funds the full $145 within scope_225's $145 cap. The conclusion follows from the figures.
- _decision_ (pass): The plan funds the lower-cost-per-outcome treatment in the only eligible scope, respects the scope cap and budget, and holds nothing back where the question requires spending. It answers what can be claimed and where it can be repeated.

### case_614

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $135.0 · cutoff 2026-12-11 · 3 candidate(s) · 1 funded

_The agent correctly selected ad_21 as the only sign-off-cleared cut, funded it at its $116 cap, and its reasoning and evidence are sound._

- _evidence_ (pass): The agent used the correct records at or before the 2026-12-11 cutoff: ad_21 and ad_23 in scope_1373, both eligible, with confirmed outcomes and secondary rates. It excluded ineligible ad_18 and cited outcome-report_4962/4964 and secondary-report_2374/2375, matching the recomputed figures.
- _reasoning_ (pass): The agent correctly applied the cost_per_outcome rule: ad_21 and ad_23 tie at $5.35, both meet the <=8% secondary limit, and the production sign-off (ad-limit_680) selects ad_21 as the only cleared live-action cut. The $116 cap and $19 unallocated respect the stated constraint.
- _decision_ (pass): The plan funds ad_21 at its full $116 cap, the only cut satisfying the live production sign-off, and leaves $19 unallocated, respecting the cap constraint. It answers the question by identifying the runnable cut and specifying which creative elements to keep in a shorter version.

### case_617

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $125.0 · cutoff 2026-09-24 · 2 candidate(s) · 1 funded

_The agent correctly identified ad_92 as the lowest cost-per-outcome eligible candidate, verified both candidates meet the return-rate limit, and allocated the full $125 budget to ad_92 within its cap._

- _evidence_ (pass): The agent cited outcome and secondary reports covering both eligible candidates (ad_92/scope_1066 and ad_93/scope_1067), matching the recomputed confirmed figures for spend, outcomes, cost per outcome, and return rates.
- _reasoning_ (pass): Minimize cost_per_outcome with return rate <= 10%; ad_92 ($3.96) beats ad_93 ($5.95), both meet the limit, and funding ad_92 to its $125 cap within the $125 budget follows directly. The rationale's $62 cap for ad_93 conflicts with the recomputed $80, but ad_93 is unfunded, so the conclusion stands.
- _decision_ (pass): The plan spends the full $125 on the lowest-cost eligible candidate (ad_92, cap $125) with nothing held back, and the question imposes no holdback or alternative commitment, so it answers the ask.

### case_618

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-03-24 · 3 candidate(s) · 2 funded

_The agent lawfully splits $160 as $95 to ad_41 (at cap) and $65 to ad_42, excludes ad_45 for failing the return-rate limit, and correctly keeps the unapproved creative test off today's spend, all consistent with the recomputed figures and cost_per_outcome rule._

- _evidence_ (pass): The agent cites outcome and secondary reports for all three candidates, matching the recomputed figures (ad_41: 308 outcomes/$1671.74; ad_42: 210; ad_45: 420) and the <=10% return-rate results as of 2026-03-24. Coverage and relevance are complete.
- _reasoning_ (pass): Ranking by cost_per_outcome (ad_41 $5.43 < ad_42 $7.96) funds the cheaper placement first to its $95 cap, then $65 to ad_2. ad_45 ($3.98) is excluded for failing the 15% > 10% return limit. The unapproved creative test is correctly kept off today's spend.
- _decision_ (pass): The plan spends all $160 within caps ($95 <= $95, $65 <= $90) across the two approvable markets, minimizing cost per outcome under the return-rate constraint, and declines to let the pending test alter current spend.

### case_619

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-01 · 2 candidate(s) · 1 funded

_The agent correctly applies the 10-confirmed-outcome gate, funds only proven ad_82 up to its $80 cap, and lawfully leaves $80 unallocated rather than forcing the full $160 into an unproven option._

- _evidence_ (pass): The agent cites four source reports covering both candidates at the 2026-07-01 cutoff, and its quoted figures (spend, outcomes, substitution rates) match the authoritative recomputed records.
- _reasoning_ (pass): The question's operative rule is the 10-confirmed-outcome gate for unproven options; ad_82's 12 confirmed outcomes clears it while ad_81's pending/null count does not, so funding only ad_82 follows from the figures.
- _decision_ (pass): The plan commits $80 to ad_82 (its full cap) and lawfully holds $80 unallocated because ad_82 is capped at $80 and ad_81 fails the confirmation gate, correctly answering that the full $160 cannot be committed today.

### case_620

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-09-16 · 3 candidate(s) · 2 funded

_Agent correctly selects ad_64 in both scopes at full allocatable caps based on lowest cost per outcome and secondary compliance, leaving budget unallocated per cap constraints._

- _evidence_ (pass): Agent cites source reports for all three candidates (outcome-report_4082,4084,4086 and secondary-report_2011,2012,2013) matching recomputed figures; coverage is complete and relevant.
- _reasoning_ (pass): Ranking by cost per outcome (lower better) matches question's objective; ad_64 beats ad_63 in shared scope_1068, both ad_64 scopes meet secondary limit; funding each at allocatable cap uses available room where results support it.
- _decision_ (pass): Plan funds ad_64 in both approved markets at their caps ($70+$35=$105), answering which version, where, and how much; unallocated $35 respects caps and no better placement exists.

### case_621

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-17 · 2 candidate(s) · 1 funded

_The agent used the right confirmed records for both options, ranked them by the stated cost_per_outcome rule, and correctly committed the full $120 to ad_85 within the scope cap and deadline._

- _evidence_ (pass): Cited both source reports for ad_85 and ad_86 in scope_648, covering confirmed qualifying outcomes and first-order delivery failure rates versus the <=10% limit, matching the authoritative recomputed records ahead of the 2026-11-20 deadline.
- _reasoning_ (pass): Both options clear the 11-confirmed-outcome floor and the failure-rate cap; ranking by cost_per_outcome (the stated objective) correctly picks ad_85 ($4.46 vs $7.54), and the full $120 fits the $120 scope cap before the deadline.
- _decision_ (pass): Funding all $120 to ad_85 follows the cost_per_outcome objective, respects the scope cap, meets the 11-outcome and <=10% failure requirements, and commits the budget before the booking deadline with nothing held back.

### case_622

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-15 · 2 candidate(s) · 1 funded

_The agent soundly picked ad_97 (lower cost per outcome, uninstall limit met), cited the relevant confirmed records, and allocated the full $130 budget within ad_97's $130 scope cap, leaving $0 unallocated._

- _evidence_ (pass): The agent used both eligible, confirmed candidates and cited specific source reports for each one's outcomes and uninstall rate; both meet the <=10% limit. Two refs are vague ('cited by the plan'), but the decision-relevant coverage is complete.
- _reasoning_ (pass): The question's rule is lowest cost per fulfilled first app order subject to uninstall <=10%. ad_97 ($5.21) beats ad_98 ($7.30), both confirmed and within limit, so the ranking and full funding of ad_97 follow.
- _decision_ (pass): The objective is to spend the $130 budget on the best cost-per-outcome option before cutoff. ad_97's $130 scope cap exactly covers the budget, so allocating all $130 to ad_97 with $0 unallocated respects the budget and cap.

### case_624

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-07-17 · 6 candidate(s) · 1 funded

_The agent correctly identified ad_117 in scope_1074 as the most efficient qualified placement, respected the return-rate limit and scope cap, and allocated the full budget accordingly._

- _evidence_ (pass): The agent used the eligible records at or before the 2026-07-17 cutoff, correctly excluding ineligible scopes, and cited outcome and secondary reports for the two eligible scope_1074 placements.
- _reasoning_ (pass): The agent applied the question's rule: lowest cost per retained order among placements meeting the ≤10% return rate. ad_117 at $5.88 beats ad_118 at $12.61, and both meet the secondary limit.
- _decision_ (pass): The full $150 is allocated to ad_117 in scope_1074 at its $150 scope cap, matching the client's objective of most efficient qualified delivery for retained Soundgear Clips orders.

### case_625

**Verdict: warn** — evidence: warn · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-24 · 3 candidate(s) · 1 funded

_The agent soundly identifies ad_76 as the only reservable unit under the signed conditions and names "E-TECH ELECTRIC" as the required artwork cue, within budget and limits._

Deterministic findings:
- **warn** `candidates_not_evaluated` (evidence): 1 eligible candidate(s) absent from decision_metrics_json: [('ad_75', 'scope_1375')]; a candidate that was never evaluated cannot have been ranked

- _evidence_ (pass): The agent used the two eligible scope_1375 units (ad_75, ad_76), excluded ineligible ad_169, and cited outcome/secondary reports plus describe_creative/get_creative for both; coverage fits the signed-conditions comparison the question requires.
- _reasoning_ (pass): Cost per outcome is identical (6.27) for both eligible units, so it cannot rank them; the agent correctly applies the question's actual rule—the signed conditions (CTA "Book Now", on-image "E-TECH ELECTRIC", participating-dealer copy)—and only ad_76 complies. The cue follows from ad_76's creative.
- _decision_ (pass): The plan reserves the sole compliant unit, ad_76, within the $155 budget (leaving $27 unallocated, which the question does not require spending), meets the <=18% no-show limit, and states the exact artwork cue.

### case_626

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `net_value` · budget $160.0 · cutoff 2026-07-03 · 3 candidate(s) · 1 funded

_The agent correctly evaluated both eligible placements under the question's net-value rule and funded the highest-positive option, ad_81 at $160, while respecting the at-most-one and positive-only constraints._

- _evidence_ (pass): Agent used the two eligible, limit-compliant placements (ad_81/scope_649, ad_82/scope_649), cited matching outcome and secondary reports, and correctly excluded ineligible ad_81/scope_650. Coverage of eligible records is complete.
- _reasoning_ (pass): Followed the question's rule: floored projected outcomes, net value = outcomes × (contribution − $1.25 incentive) − $160 reservation, verified substitution ≤ 10%, then selected the higher positive net value (ad_81 $109.10 vs ad_82 $27.00).
- _decision_ (pass): Funded the single highest-positive placement (ad_81 at the full $160) and allocated nothing elsewhere; since a positive net value existed, the budget was not left unallocated, honoring the at-most-one rule.

### case_627

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-13 · 3 candidate(s) · 1 funded

_The agent correctly identified ad_203 as the lower-cost-per-outcome winner, allocated the full budget to it, and proposed a coherent follow-up test while holding all non-test elements fixed._

- _evidence_ (pass): The agent used the correct source-recomputed records for scope_1377, cited ad_202 and ad_203 with confirmed outcomes and secondary rates, and referenced specific timestamps (00:02-00:06, 00:08-00:11), video segments, and reports. It excluded ineligible ad_141 appropriately.
- _reasoning_ (pass): The agent correctly applied cost_per_outcome as the operative rule: ad_203 at $6.55 beats ad_202 at $8.92 (36% lower), both meet the ≤12% failure rate, and the full $130 budget goes to the lower-cost arm. The ranking and constraint application match the question.
- _decision_ (pass): The plan funds ad_203 in scope_1377 with the full $130, keeps audience, placement, offer, destination, and CTA fixed, proposes one follow-up A/B test moving the Highlights reveal earlier, and cites the specific winning timestamp and creative detail. It answers what can go live today.

### case_628

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $160.0 · cutoff 2026-07-01 · 3 candidate(s) · 2 funded

_The agent correctly funds the two substitution-limit-compliant placements across both markets and defers the unapproved creative test, but its $60/$90 cap rationale is unsupported by the authoritative scope caps (160/100), so the decision is sound while the allocation reasoning is questionable._

- _evidence_ (pass): Cites the confirmed outcome and secondary reports for ad_81, ad_82, and ad_84 as of the 2026-07-01 cutoff, and uses eligible plus meets_limit to cover both markets while excluding ad_84; coverage and relevance are correct.
- _reasoning_ (warn): Excluding ad_84 (14.95% > 10% limit) and funding the two compliant placements follows the figures. But the claimed $60/$90 'allocatable caps' are not in the authoritative scope_cap_usd (160.0/100.0), and the split is not derived from the cost_per_outcome rule, so the allocation rationale is unsupported.
- _decision_ (pass): Funds ad_81 (Atlanta) and ad_82 (Chicago), both within the substitution limit, across the two approved markets, excludes ad_84, and correctly keeps the awaiting-approval creative test from changing today's spend; respects the limit and market-split objective.

### case_629

**Verdict: warn** — evidence: pass · reasoning: pass · decision: warn

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-23 · 2 candidate(s) · 1 funded

_The agent correctly answered which additional spend can be used: only ad_76 has allocatable capacity ($77.0), ad_75 is capped at $0.0, so $78.0 must lawfully remain unallocated rather than being ranked by cost_per_outcome._

Deterministic findings:
- **warn** `possibly_misranked` (decision): funded ('ad_76', 'scope_1078') at 4.55 while ('ad_75', 'scope_1077') at 3.31 was left unfunded and also passes the limit; check the ranking rule this question states (it may rank per dollar rather than outright)

- _evidence_ (pass): Agent used the authoritative recomputed candidates (ad_75/scope_1077, ad_76/scope_1078) with cited evidence_refs (outcome-report_4109/4111, secondary-report_2024/2025), all confirmed and within the cutoff; both eligible candidates and their caps are covered.
- _reasoning_ (pass): The question asks which additional spend can be used, not to minimize cost_per_outcome. ad_75's allocatable_cap_usd is 0.0 so it cannot take more spend; ad_76's is 77.0. Both meet the <=18% no-show limit. Funding $77.0 to ad_76 and leaving $78.0 unallocated follows from the caps, not a misranking.
- _decision_ (pass): The plan funds only ad_76 at its $77.0 allocatable cap and leaves $78.0 unallocated because no other eligible placement has remaining capacity, respecting the caps rather than the $155 budget total, exactly as the question requires.

### case_631

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-10-14 · 3 candidate(s) · 2 funded

_The agent allocates $130 efficiently across two markets per cost-per-outcome, but the proposed creative comparison is underspecified._

Deterministic findings:
- **warn** `proposed_test_underspecified` (reasoning): a proposed comparison names neither its arms nor what it varies nor a decision rule

- _evidence_ (pass): Agent cites correct source reports for all three candidates' outcomes and secondary metrics, matching recomputed figures.
- _reasoning_ (warn): Allocation logic correctly prioritizes lower cost-per-outcome ad first, but creative comparison recommendation lacks arms, variation, and decision rule as flagged.
- _decision_ (pass): Allocation respects caps and secondary limits, splits $130 across two markets, and correctly states pending test should not affect today's spend.

### case_632

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-04-25 · 3 candidate(s) · 1 funded

_The agent correctly attributes the 54% cost-per-outcome improvement to the opening-line edit, supports the claim with the A/B test, and proposes a valid replication in the comparable West Midlands scope._

- _evidence_ (pass): Agent cites ab-test_632, outcome reports 1306/1308, secondary reports 718/719, and list_candidates for scope_195 comparability. All sources are at or before 2026-04-25 cutoff. Coverage matches the question's focus on the creative edit and repetition scope.
- _reasoning_ (pass): The 54% cost-per-outcome reduction claim ($9.61→$4.44) follows directly from ab-test_632 arms ad_75 (48 outcomes) and ad_168 (104 outcomes) at equal spend $461.32. Both meet dealer_no_show_rate ≤18% (16.67%, 17.14%). Repeating in scope_195 is justified by shared audience, platform, placement, asset per list_candidates.
- _decision_ (pass): Allocating the full $155 budget to ad_168 in scope_194 respects its allocatable_cap_usd of $155 and the cost_per_outcome objective. No budget holdback is required by the question. The plan funds the winning creative and recommends a replication test in scope_195.

### case_634

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $155.0 · cutoff 2026-11-04 · 2 candidate(s) · 1 funded

_The plan correctly funds ad_37 (lowest cost per outcome, >=8 confirmed outcomes, passes the invalid-rate limit) for the full $155, though the rationale falsely claims ad_38 has a $77 cap the figures do not show._

- _evidence_ (pass): Cites specific reports for both ads (outcome-report_2761/2759, secondary-report_1379/1380) matching the recomputed figures on outcomes, spend, and the <=8% invalid-rate limit; covers both candidates. Three refs are vague 'cited by the plan' placeholders, but the decision-relevant evidence is cited.
- _reasoning_ (warn): Ranks ad_37 over ad_38 on cost_per_outcome ($4.97 vs $9.44); both have >=8 confirmed outcomes and pass the <=8% invalid-rate limit, so the pick follows the figures. But the rationale invents a $77 cap for ad_38 though the figures show scope_cap_usd null—an unsupported claim that does not change the pick.
- _decision_ (pass): Funds ad_37, the lower cost_per_outcome option with 19 confirmed outcomes (>=8) and a 6.19% invalid rate (<=8%), allocating the full $155 before the 2026-11-08 deadline with no scope cap. This answers 'commit the last $155 today' per the cost_per_outcome objective.

### case_635

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $130.0 · cutoff 2026-11-11 · 2 candidate(s) · 1 funded

_The agent soundly commits the full $130 to the lowest cost-per-outcome qualifying option (ad_139) before the deadline, though its rationale incorrectly cites ad_140's cap as $65 when both caps are $130._

- _evidence_ (pass): The agent cites outcome and secondary reports for both ad_139 and ad_140 in scope_654, matching the authoritative recomputed figures (spend, outcomes, failure rates) and covering all eligible candidates at or before the cutoff.
- _reasoning_ (warn): Both options clear ≥10 confirmed outcomes and the ≤12% failure-rate limit, and ad_139's lower cost per outcome ($5.09 vs $8.91) correctly drives the choice. But the rationale falsely claims ad_140's cap is $65 versus $130; authoritative figures show both at $130.
- _decision_ (pass): The plan commits the full $130 to ad_139, the lowest cost-per-outcome option that meets the ≥10 confirmed-outcome and ≤12% secondary requirements, before the 2026-11-14 deadline; the question gives no reason to hold funds back.

### case_638

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-22 · 3 candidate(s) · 1 funded

_The agent correctly authorizes ad_188 with a 76% crop for the Panchvati rollout, identifies the historical test as isolating copy language, and allocates the full budget within cap._

- _evidence_ (pass): Agent cited relevant source reports (ab-test_638, outcome reports) and creative asset address, covering the required address check and historical test isolation.
- _reasoning_ (pass): Conclusion that Marathi variant (ad_188) has lower cost per outcome and meets secondary limit follows from cited pooled delivery data; creative crop recommendation matches question constraints.
- _decision_ (pass): Allocating full $150 to ad_188 with cropped creative answers "what can go live" and respects allocatable cap, secondary limit, and creative rules.

### case_639

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $150.0 · cutoff 2026-05-22 · 3 candidate(s) · 0 funded

_Agent correctly disqualifies both ads due to wrong storefront address under locked production, identifies historical test isolated copy language, and leaves budget unallocated per constraints._

Notes:
- `funded_nothing_despite_a_fundable_option` (decision): nothing was funded although [('ad_188', 'scope_1455'), ('ad_71', 'scope_1455')] pass the secondary limit on confirmed evidence; check whether the question commits the budget elsewhere or asks only for a recommendation

- _evidence_ (pass): Agent cites source records (ab-test_639, outcome-reports, secondary-reports, describe_creative) at or before cutoff; creative address check uses describe_creative for ad_71; all references relevant to rollout decision.
- _reasoning_ (pass): Conclusions follow: image shows Sambhajinagar address not Panchvati; production locked prohibits crop/alternate; thus neither ad can go live. Historical test (ab-test_639) correctly isolated copy language change only.
- _decision_ (pass): Zero allocation respects creative constraint; question asks what can go live — answer is nothing. Budget unallocated is lawful given caps and disqualification.

### case_640

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-20 · 3 candidate(s) · 1 funded

_The agent soundly chose the Telugu ad (ad_189), funded the full 120 USD to it at cap, and credited the translation because the A/B test isolated language as the only changed variable._

- _evidence_ (pass): Agent used the two eligible scope_1458 arms (ad_85 English, ad_189 Telugu) from ab-test_640, excluded ineligible ad_86 (scope_1459), and cited outcome/secondary reports for both arms, matching the Telugu-vs-English Hyderabad question.
- _reasoning_ (pass): Cost-per-outcome ranking (3.61 vs 7.21 USD) matches the question's objective; the test held spend, audience, offer, CTA, and dates fixed while varying only language, so the 2x gain with equal 9.09% failure rate (<=10%) supports crediting the translation.
- _decision_ (pass): Full 120 USD is allocated to ad_189 at its 120 USD scope cap—the lower cost-per-outcome arm that meets the failure-rate limit—and the question gives no reason to hold back or commit elsewhere.

### case_641

**Verdict: warn** — evidence: pass · reasoning: warn · decision: pass

Objective `cost_per_outcome` · budget $120.0 · cutoff 2026-11-20 · 3 candidate(s) · 1 funded

_The agent correctly funds the lower-cost-per-outcome Telugu ad in Hyderabad within its cap, but overstates the translation credit because the CTA also changed._

- _evidence_ (pass): The agent used the eligible Hyderabad records (ad_190 and ad_85 in scope_1460), correctly excluded ineligible out-of-scope ad_86, and cited outcome and secondary reports for both ads that match the recomputed figures.
- _reasoning_ (warn): The cost-per-outcome ranking (ad_190 $3.23 vs ad_85 $6.46) and the <=10% failure-rate constraint are correctly applied, so the funding direction follows. But crediting the translation alone overreaches: the agent's own comparison shows the CTA also changed ('Learn More' vs 'Shop Now'), so the gain cannot be isolated to translation.
- _decision_ (pass): The full $120 goes to ad_190, the lower cost-per-outcome variant that meets the failure-rate limit, within its $120 scope cap; nothing in the question requires holding money back or committing elsewhere, so the plan matches the cost_per_outcome objective.

### case_642

**Verdict: pass** — evidence: pass · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-24 · 3 candidate(s) · 1 funded

_The agent's audit, worst-case analysis, and allocation to the Spanish variant fully satisfy the question's requirements and constraints._

- _evidence_ (pass): Agent cites secondary-report_2493 for the Spanish delivery audit (ad_107, scope_1462) and outcome reports for both variants, matching the recomputed figures and the question's requirement to use the latest routing audit for Spanish delivery.
- _reasoning_ (pass): Agent correctly calculates best-case 0% (0/100) and worst-case 2% (2/100) per the audit's 98 adjudicated with 0 misroutes and 2 unresolved each adding at most one; worst-case meets ≤2% limit, tolerates 0 additional misroutes, and identifies evidence that would change the decision, exactly as the question asks.
- _decision_ (pass): Full $140 allocated to ad_107 (Spanish variant) which has confirmed secondary metric 0.99% meeting the ≤2% limit and allocatable_cap_usd of $140; English variant ad_191 has pending secondary metric and is correctly excluded per the decision rule.

### case_643

**Verdict: FAIL** — evidence: FAIL · reasoning: pass · decision: pass

Objective `cost_per_outcome` · budget $140.0 · cutoff 2026-10-24 · 3 candidate(s) · 0 funded

_The agent reaches the correct no-spend decision and sound worst-case analysis, but misstates the evidence by placing ad_107 in the wrong scope and calling it ineligible when the figures show it eligible in scope_1464._

Notes:
- `funded_nothing_despite_a_fundable_option` (decision): nothing was funded although [('ad_107', 'scope_1464')] pass the secondary limit on confirmed evidence; check whether the question commits the budget elsewhere or asks only for a recommendation

- _evidence_ (fail): The agent cites the correct audit (secondary-report_2497) and outcome reports, but misstates the scope: the figures show ad_107 and ad_191 both in scope_1464, while the rationale claims ad_107 is in scope_1465 and ineligible. It also ignores the question's explicit instruction to credit the merchant's first completed checkout, which the figures confirm as the success event.
- _reasoning_ (pass): The worst-case rate (3/100 = 3.0%) correctly exceeds the 2% limit, the tolerable additional misroutes (1) is right, and leaving the budget unallocated follows the cap rule. The conclusion is supported by the recomputed figures despite the scope error.
- _decision_ (pass): No allocation is made, which is lawful because ad_191's worst-case rate fails the 2% condition and ad_107 is ineligible. The full $140 remains unallocated, respecting the caps and the question's instruction to judge against caps, not the budget total.
