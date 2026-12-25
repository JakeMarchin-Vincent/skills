# Example

Expected output for the `Run` prompt, written to the skill's output format. Hand-checked against the input. Not a recorded model run.

```text
Business: Riverbend Lamps (riverbendlamps.example)   Snapshot: 1 Dec

| Engine | Date | Question | Mentioned | Linked | Other cited domains | Status |
| ChatGPT | 1 Dec | best lamp repair in Geelong | yes | yes | yelp.example | cited |
| Perplexity | 1 Dec | best lamp repair in Geelong | no | no | localdirectory.example | absent |
| Gemini | 1 Dec | best lamp repair in Geelong | - | - | - | missing data (error) |

Summary
- Linked in 1 of 2 completed answers. Mentioned without a link in 0.
- Missing data: Gemini returned an error.
- Cited instead: yelp.example (1), localdirectory.example (1)

Next check: same question, same three engines, on 1 Jan.
```
