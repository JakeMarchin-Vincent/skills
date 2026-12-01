---
name: geo-citation-check
description: Use when comparing which AI assistants cite a business.
license: MIT
metadata:
  version: "1.1.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Compare AI citations

Turn the user's saved answers from AI assistants (ChatGPT, Perplexity, Gemini, Copilot and others) into a per-engine table of mentions, links and missing data. It works from observations the user supplies. It never queries an assistant itself.

## When to use

- The user pasted or exported answers from one or more assistants to the same questions.
- They ask "are we showing up in AI answers", "who gets cited instead of us", or want a baseline to compare later.
- Not for predicting rankings or traffic.

## Prereqs

- The business name and website domain.
- For each observation: engine, date, the exact question, and the answer text with any links.
- If engine, date or question is missing for an answer, ask for it. Without them, the row can't be compared later.

## Run

> Business: Riverbend Lamps, riverbendlamps.example. Question: "best lamp repair in Geelong". ChatGPT, 1 Dec: mentions Riverbend Lamps, links riverbendlamps.example and yelp.example. Perplexity, 1 Dec: lists two other shops, cites localdirectory.example. Gemini, 1 Dec: error, no answer.

## Procedure

1. **One row per observed answer.** Engine, date, question, brand mentioned (yes/no), linked to the business (yes/no), other cited domains. Keep URLs exactly as supplied. **Done:** every observation is a row.
2. **Classify each row.** A plain-text mention is not a citation; only a link to the business counts. A provider error or blank is `missing data`. A completed answer without the business is an `observed absence`. **Done:** every row has one of: cited, mentioned only, absent, missing data.
3. **Count with denominators.** "Mentioned in 1 of 2 completed answers". Missing data is excluded from the denominator and reported separately. **Done:** every count has its denominator.
4. **Compare like with like.** Group by question, then by engine. Never pool different questions into one rate. **Done:** results are split by engine.
5. **List who is cited instead.** Other domains, with how many answers cited each. **Done:** listed.
6. **Set the next observation.** For a single snapshot, recommend repeating the same questions on the same engines on a named date. **Done:** one dated next check.

## Output

```text
Business: <name> (<domain>)   Snapshot: <date(s)>

| Engine | Date | Question | Mentioned | Linked | Other cited domains | Status |

Summary
- Linked in <x> of <n> completed answers. Mentioned without a link in <y>.
- Missing data: <engines and reasons>
- Cited instead: <domain> (<count>), ...

Next check: same <n> questions, same engines, on <date>.
```

## Pitfalls

- Counting a name in plain text as a citation.
- Treating an error as an absence, or dropping it silently.
- Claiming a trend from one snapshot, or a cause for any result.
- Claiming market share or search traffic from this data.
- Inventing a source, or saying you queried an assistant.

## Verify

- Each count can be re-done by hand from the table.
- Every URL in the table appears in the input.
- Eval cases: [evals/evals.json](evals/evals.json).
