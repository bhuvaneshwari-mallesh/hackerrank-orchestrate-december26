# Token usage and cost - full 500-case run

## Totals

- Run(s): `full500`
- Cases: 500
- Model calls: 3833 (3824 succeeded, 9 failed, 0 were retries)
- Prompt tokens: 21,671,511
- Completion tokens: 1,949,758 (of which 1,190,253 reasoning)
- Cached prompt tokens: 12,031,424
- Total tokens: 23,621,269
- Cost charged by the provider: $7.1355
- Paid-equivalent cost at list price: $5.9186

## Per case

| | calls | cost (USD) |
|---|---|---|
| mean | 7.7 | 0.0118 |
| median | 8 | 0.0104 |
| p90 | 11 | 0.0199 |
| max | 27 | 0.0409 |

## By purpose

| purpose | calls | prompt | completion | cost (USD) |
|---|---|---|---|---|
| tool_turn | 3270 | 19,704,470 | 1,888,740 | 6.5465 |
| interpret | 522 | 1,936,184 | 19,320 | 0.5644 |
| describe_creative | 41 | 30,857 | 41,698 | 0.0246 |

## By model

| model | calls | prompt | completion | cost (USD) |
|---|---|---|---|---|
| `nvidia/nemotron-3-ultra-550b-a55b` | 3792 | 21,640,654 | 1,908,060 | 7.1109 |
| `nvidia/nemotron-3.5-super-vl` | 41 | 30,857 | 41,698 | 0.0246 |

## Failed calls

| status | count |
|---|---|
| 402 | 9 |

Every attempt is logged, so a call that was retried successfully still appears here.

## Notes

- This is the run that produced the submitted output.csv: run id full500, prod profile, 8 workers.
- Cost is what OpenRouter charged per call, read from each response, not an estimate.
- The 9 failed calls are HTTP 402 in_flight_budget_exhausted: the provider reserves budget per concurrent request and refused calls that would overcommit the remaining balance. Credit was not exhausted. Those 9 cases were resumed and completed, and that 402 is now retried.
- The case counts include resumed cases: 9 after the in-flight refusals, 10 re-run once delivery pooling was corrected, and 2 more (case_189, case_643) after defects the evaluator found. Resumed cases are charged again and appear here.
- Vision calls are cached by media file content, so a creative shared across cases is paid for once.
- The evaluator judge runs on its own ledgers under runs/eval-*, and is not counted here.
