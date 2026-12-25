---
name: product-journey
description: "Map one app from how people find it to paying and coming back, with the status of every step and the worst break. Use when someone says map the journey, how does this app fit together, where do people get stuck, or before a spec, redesign or pricing work."
version: 0.1.0
license: MIT
metadata:
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Product journey

One map per product. It joins the path a person takes, the screens, the AI work and how money changes hands. It does not redesign the screens.

## When to use

- Someone asks how an app fits together, or where it breaks.
- Before a spec, redesign or pricing work.
- Not for reviewing one screen.

## Prereqs

- The product docs, open issues and, where possible, the live app and code.

## Run

A prompt you can paste:

> "Map this product end to end and show me where it breaks."

## Procedure

1. **Read first.** Check the docs, open issues, live app and code. **Done:** you can name the person, their job, the paid result and why they come back.
2. **Draw this product's journey.** Use the person's own words and order. Then check for gaps: how they find it, start, first result worth keeping, repeated job, where output goes, payment, return and sharing. A missing item is a gap to name, not a step to invent. **Done:** each step records what they do, the screen, its status (works, partial or missing, with evidence) and the data it needs.
3. **Compare.** Map two or three products doing the same job from real use and docs. Note where they are simpler, charge or stop short. Borrow single-step ideas from other fields only after this.
4. **Map the AI layer.** For each AI step record the model call, instructions file, test examples, tools, cost, time and status.
5. **List the breaks.** Anything unsafe goes at the top: exposed personal data, lost data, or a way to take the app down. Then worst first, asking if each one stops someone reaching the paid result.
6. **Draw it and write it.** A diagram first, then [the page](references/journey-template.md). Ask at most four questions that would change the map.

## Pitfalls

- Forcing a standard funnel onto a product that has its own.
- Copying another product's whole flow.
- Writing guesses as facts. Mark them as guesses.
- An AI step with no test examples is partial, never working.

## Verify

- Every step has a status with evidence or is marked as a guess.
- The top break links to an issue or says there is none.
- Test the skill with [evals/evals.json](evals/evals.json).

## References

- [journey-template.md](references/journey-template.md)
