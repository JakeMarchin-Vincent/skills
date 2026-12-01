# Example

Expected output for the `Run` prompt, written to the skill's output format. Hand-checked against the input. Not a recorded model run.

```text
Verdict: Revise. Two claims don't match the facts.

Findings
1. "ships Friday" - dispatch is an estimate, not a promise.
2. "Shipping is free" - shipping costs $12.

Suggested draft
We expect to dispatch your order on Friday. Shipping is $12. Please reply with your delivery address so we can send it.

Next: confirm the $12 fee is right for this customer's postcode before sending.
```
