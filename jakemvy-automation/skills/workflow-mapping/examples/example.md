# Example

Expected output for the `Run` prompt, written to the skill's output format. Hand-checked against the input. Not a recorded model run.

```text
Path: customer email -> Sam logs it -> workshop prices it -> Sam writes quote -> Jo approves -> Sam emails PDF

| # | Step | Who | Receives | Hands over | Active | Waiting |
| 1 | Log request | Sam | customer email | spreadsheet row | 10 min | up to a morning |
| 2 | Get price | Workshop | Slack message | price | unknown | ~1 day |
| 3 | Write quote | Sam | price | Word quote | 15 min | - |
| 4 | Approve | Jo | Word quote | approval | unknown | ~2 days |
| 5 | Send | Sam | approval | emailed PDF | unknown | - |

Effort: 20 quotes x 25 min (steps 1 and 3) = 500 min, about 8.3 hours a week (excludes unknown steps)
Waiting: about 3 days per quote
Bottleneck: Jo's approval - about 2 days

Try next: Jo approves quotes under an agreed amount in one daily batch at 4pm. Owner: Jo. Measure: days from request to sent quote, now about 3; check after 2 weeks.
```
