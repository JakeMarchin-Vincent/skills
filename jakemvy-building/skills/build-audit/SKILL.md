---
name: build-audit
description: "Audit a web app without changing it: a 12 area scorecard with evidence and a ranked list of gaps. Use when someone says audit this app, how good is it, what are the biggest problems, or before planning a rebuild. Not a penetration test."
version: 0.1.0
license: MIT
metadata:
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Build audit

A read-only audit of a web app. It gives a 12 area scorecard, screenshots and a ranked gap list. It never fixes anything.

## When to use

- Someone asks how good an app is, or what it would take to make it better.
- Before writing a spec for a rebuild.
- Not a penetration test and not a legal accessibility certificate.

## Prereqs

- A live or preview address. A browser tool.
- For code checks, read access to your own repo.
- Permission to audit. For an app you do not own, look at public pages only.

## Run

A prompt you can paste:

> "Audit this app and tell me the five biggest gaps."

## Procedure

1. **Read first.** Name the product, its user, its main journey and what brings them back. **Done:** anything unclear is marked unknown.
2. **Map screens.** List every destination, including first-run and empty states. **Done:** the main journey has a clear start and finish.
3. **Capture.** Screenshot each screen at 390 and 1440 wide, plus loading, empty and error states. A screen behind a sign-in you cannot use is recorded as blocked.
4. **Measure.** Run a mobile speed test. Check contrast, keyboard use and reduced motion. In your own repo, check sign-in on private routes, server permission checks, secrets and dependency audit.
5. **Score.** Score all areas from [the scorecard](references/scorecard.md) from 0 to 5, each with evidence.
6. **Confirm.** Reproduce the biggest gaps on a local or test copy with made-up data, and say which ones you confirmed and which you only read in the code. On a live app, send nothing that writes data or could break it.
7. **Gap list.** One line per gap: gap, evidence, priority, fix. P0 is broken, unsafe or losing data. P1 is friction or a missing state. P2 is polish. Walk the main journey once more for what you missed.
8. **Write it up.** Summary, scorecard, top five gaps, full list, unknowns and screenshots.

## Pitfalls

- Editing the app or its data during an audit.
- Probing someone else's app beyond normal use, or signing in with their login.
- Giving a score without evidence.
- Filling empty screens with made-up data.

## Verify

- No area is blank. Areas you could not see are marked unknown.
- Every score under 4 has a gap that explains it.
- Test the skill with [evals/evals.json](evals/evals.json).

## References

- [scorecard.md](references/scorecard.md)
