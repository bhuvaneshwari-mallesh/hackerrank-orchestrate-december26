# Usage report: full 500-case run

## Totals

- Run(s): `full500, prod-20261213T104504Z`
- Cases: 500
- Model calls: 4168 (4158 succeeded, 10 failed, 1 were retries)
- Prompt tokens: 24,098,849
- Completion tokens: 2,168,716 (of which 1,317,193 reasoning)
- Cached prompt tokens: 14,071,211
- Total tokens: 26,267,565
- Cost charged by the provider: $7.7002
- Paid-equivalent cost at list price: $6.4200

## Per case

| | calls | cost (USD) |
|---|---|---|
| mean | 8.3 | 0.0128 |
| median | 8 | 0.0107 |
| p90 | 14 | 0.0227 |
| max | 27 | 0.0463 |

## By purpose

| purpose | calls | prompt | completion | cost (USD) |
|---|---|---|---|---|
| tool_turn | 3561 | 21,937,283 | 2,106,119 | 7.0720 |
| interpret | 566 | 2,130,709 | 20,899 | 0.6036 |
| describe_creative | 41 | 30,857 | 41,698 | 0.0246 |

## By model

| model | calls | prompt | completion | cost (USD) |
|---|---|---|---|---|
| `nvidia/nemotron-3-ultra-550b-a55b` | 4127 | 24,067,992 | 2,127,018 | 7.6756 |
| `nvidia/nemotron-3.5-super-vl` | 41 | 30,857 | 41,698 | 0.0246 |

## Failed calls

| status | count |
|---|---|
| 402 | 10 |

Every attempt is logged, so a call that was retried successfully still appears here.

## Notes

- Scope: every model call the SOLUTION made against the scored dataset. That is the full run of 2026-12-13 plus the re-runs that followed it -- 29 cases regenerated after the scope-cap fix, 14 after the judged audit, and 6 earlier individual re-runs. Failed calls are included, so these are the figures the provider charged rather than an estimate.
- The EVALUATOR is a separate program and its cost is NOT in the totals above. Its judged layer made 1,039 calls covering 500 cases, 2,411,071 prompt and 4,615,129 completion tokens, for $3.3334 as charged. Its deterministic layer makes no model calls at all: it recomputes every figure from the sqlite records in pure Python. Solution and evaluator together: $11.0336.
- Costs are read from the provider usage field on each response, not modelled. Cached prompt tokens bill at a lower rate, which is why the charged total is below the list-price figure.
