---
name: your-skill-name
description: Use when <one trigger, under 60 characters>.
version: 0.1.0
license: MIT
metadata:
  author: "Jake Marchin-Vincent"
  org: "EMVY"
  internal: true  # hides the template from `npx skills`. Delete this line in a real skill.
---

# Your skill name

One or two lines. What the skill does and what it does not do.

## When to use

- The request or situation that should trigger this skill.
- When **not** to use it, and what to use instead.

## Prereqs

- Tools, accounts or files the agent needs. Say "none" if none.
- No secrets in this file. Read them from the environment.

## Run

A prompt a user can paste:

> "<example request>"

## Procedure

1. **Step name.** What to do. **Done:** how the agent knows the step is finished.
2. **Step name.** What to do. **Done:** the check.
3. **Step name.** What to do. **Done:** the check.

## Pitfalls

- A mistake agents make here, and how to avoid it.
- A case where the skill should stop and ask.

## Verify

- How the user or agent checks the result is right.
- Link the eval cases: [evals/evals.json](evals/evals.json).
