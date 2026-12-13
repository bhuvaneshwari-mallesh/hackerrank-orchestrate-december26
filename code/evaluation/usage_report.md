# Token usage and cost — full 500-case run

## Totals

- Run(s): `full500`
- Cases: 500
- Model calls: 3740 (3731 succeeded, 9 failed, 0 were retries)
- Prompt tokens: 21,077,745
- Completion tokens: 1,897,880 (of which 1,159,143 reasoning)
- Cached prompt tokens: 11,669,445
- Total tokens: 22,975,625
- Cost charged by the provider: $6.8960
- Paid-equivalent cost at list price: $5.7650

## Per case

| | calls | cost (USD) |
|---|---|---|
| mean | 7.5 | 0.0115 |
| median | 8 | 0.0104 |
| p90 | 10 | 0.0192 |
| max | 18 | 0.0344 |

## By purpose

| purpose | calls | prompt | completion | cost (USD) |
|---|---|---|---|---|
| tool_turn | 3190 | 19,161,180 | 1,837,358 | 6.3220 |
| interpret | 509 | 1,885,708 | 18,824 | 0.5493 |
| describe_creative | 41 | 30,857 | 41,698 | 0.0246 |

## By model

| model | calls | prompt | completion | cost (USD) |
|---|---|---|---|---|
| `nvidia/nemotron-3-ultra-550b-a55b` | 3699 | 21,046,888 | 1,856,182 | 6.8713 |
| `nvidia/nemotron-3.5-super-vl` | 41 | 30,857 | 41,698 | 0.0246 |

## Failed calls

| status | count |
|---|---|
| 402 | 9 |

Every attempt is logged, so a call that was retried successfully still appears here.

## Notes

- This is the run that produced the submitted output.csv (run id full500, prod profile, 8 workers, resumed for 9 cases at 3 workers).
- Cost is the figure OpenRouter charged per call, read from each response, not an estimate.
- The 9 failed calls are HTTP 402 in_flight_budget_exhausted: the provider reserves budget per concurrent request and refused calls that would overcommit the remaining balance. Those 9 cases were resumed and completed; every scored case is present in output.csv.
- Vision calls are cached by media file content, so a creative shared across cases is paid for once.
