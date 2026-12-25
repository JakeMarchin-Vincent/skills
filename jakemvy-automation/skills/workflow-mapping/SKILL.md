---
name: workflow-mapping
description: Use when mapping a recurring job to find lost time.
license: MIT
metadata:
  version: "1.1.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Map a workflow

Turn someone's description of a repeated job into a handoff map: who does each step, what they pass on, and where time goes working versus waiting. End with one small change to try and how to measure it.

## When to use

- Someone describes a process that repeats: quoting, onboarding, invoicing, approvals, booking.
- They ask where time goes, what's slow, or what to automate first.
- Not for building the automation. Map it first; build later.

## Prereqs

- What starts the job (the trigger) and what counts as finished. Ask if either is missing and the map needs it.
- Who does each step and the tools they use. Mark gaps `unknown` rather than guessing.
- Volume (how often) and time per step, if known. Not required.

## Run

> Map our quoting. A customer emails a request. Sam reads it each morning and copies details into a spreadsheet (10 min). Sam asks the workshop for a price by Slack and waits, usually a day. Then Sam writes the quote in Word (15 min) and Jo approves it (often waits 2 days). Sam emails the PDF. About 20 quotes a week.

## Procedure

1. **Write the path in one line.** Trigger -> step -> step -> finish. **Done:** someone new could follow it.
2. **Build the table.** One row per step: who, what they receive, what they hand over, active time, waiting time. Keep human decisions such as approvals as their own steps. **Done:** every step is a row; gaps say `unknown`.
3. **Do the arithmetic.** Weekly active effort only when both volume and active time are known. Show the sum, units and assumptions. Report waiting time separately, as elapsed time. **Done:** every number shows how it was calculated.
4. **Find the biggest loss.** Usually the longest wait or the step repeated most. Say which, with its number. **Done:** one named bottleneck.
5. **Pick one small change.** Something one named person could try next week, with a before and after measure. Call it a hypothesis until it's measured. **Done:** one change, one owner, one measure.

## Output

```text
Path: <trigger> -> <step> -> ... -> <finish>

| # | Step | Who | Receives | Hands over | Active | Waiting |

Effort: <volume> x <active per item> = <weekly total> (assumes <...>)
Waiting: <elapsed per item>
Bottleneck: <step> - <number>

Try next: <change>. Owner: <person>. Measure: <before> -> check <after> in <period>.
```

## Pitfalls

- Inventing times or volumes. Mark them `unknown`.
- Adding working and waiting time together. They are different costs.
- Dropping approvals to make the map look faster. Decisions stay on the map.
- Recommending a big system change. One small, testable change.
- Stating a saving as fact before anyone has measured it.

## Verify

- Recompute the weekly effort from the table; it should match.
- Every step in the user's description appears in the table.
- Eval cases: [evals/evals.json](evals/evals.json).
