# Example

Expected output for the `Run` prompt, written to the skill's output format. Hand-checked against the input. Not a recorded model run.

```text
Reader: someone with a broken lamp deciding whether to drop it off this week
Question: How long does a lamp rewire take?
Why now: 14 enquiries in October asked this (one inbox, one month)

Working headline: How long does a lamp rewire take?
Opening (2 sentences): Most rewires take 3 working days. Antique lamps take 5-7 because we inspect them first.

Sections
1. Standard rewires - evidence: 3 working days
2. Antique lamps - evidence: 5-7 working days | missing: what makes a lamp "antique"
3. Quotes - evidence: we quote after inspection | missing: typical price range
4. Dropping off - evidence: Mon-Fri | missing: opening hours, address

First-hand detail: none supplied, ask the owner for one recent antique job
Reader's next step: bring the lamp in Monday to Friday for an inspection and quote
Open questions for the owner: price range, opening hours, antique definition
```
