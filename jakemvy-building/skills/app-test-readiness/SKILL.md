---
name: app-test-readiness
description: "Take a live but messy app to a plan for testing with real users: what works, what's missing, the order to fix it and tickets to build from. Use when someone says get this ready for testers, is this ready for users, beta launch, or what's left to finish. Not for one bug or one screen."
version: 0.1.0
license: MIT
metadata:
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# App test readiness

One pass that turns a live but messy app into a plan a builder can finish. It ends with a spec and tickets, not a report. It does not build the app.

## When to use

- Someone asks to get an app ready for testing with real users.
- An app is live and nobody can say what is left.
- Not for a single bug or one screen. Fix that directly.

## Prereqs

- Read access to the code, the live app, open issues and open changes.
- A person who can make product decisions.
- A browser tool for screenshots.

## Run

A prompt you can paste:

> "Take this app from where it is now to ready for testing with real users."

## Procedure

Fill in [the brief](references/brief-template.md) first. If the owner wrote their own brief, use theirs.

1. **Angle and journeys.** Name who buys, what result they pay for and who uses it. Compare two or three angles, pick one and say why. Map one journey per real entry point. **Done:** every entry point has a first screen and a way into the full loop.
2. **Same-job research.** Study four to six products doing the same job for the same person, from real app screens. **Done:** the owner has picked references.
3. **App structure.** Draw every page and how you move between them. Include settings, account, billing, sign-in and empty states. **Done:** there are no dead ends.
4. **AI layer.** List every AI job with its model call, tools, output shape, cost and time. **Done:** each job has 10 to 20 real examples and a score, or is marked partial.
5. **Main screen.** Check the streaming, stop, retry, empty, loading and error states. **Done:** drafts survive a reload.
6. **Layout and text.** Offer three directions as rendered screens at phone and desktop width. **Done:** the owner picked one and labels are short.
7. **Plan.** Walk [the readiness checklist](references/readiness-checklist.md) line by line. Write the ordered steps, the spec and the tickets. **Done:** each ticket names what blocks it.

## Pitfalls

- Trusting old docs. Check the live app and code first.
- Calling a feature working without evidence. Partial is not ready.
- Handing the owner open options. Recommend one and ask for a yes.
- Using real personal data in tests without a privacy review.

## Verify

- Every checklist line is marked works, partial or missing, with evidence.
- The owner has an ordered list and tickets exist.
- Test the skill with [evals/evals.json](evals/evals.json).

## References

- [brief-template.md](references/brief-template.md)
- [readiness-checklist.md](references/readiness-checklist.md)
