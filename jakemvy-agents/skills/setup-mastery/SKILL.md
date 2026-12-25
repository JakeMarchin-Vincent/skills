---
name: setup-mastery
description: "Set up, check or repair Claude Code so it works the way its owner works: instructions, projects, skills, safety, memory, helpers and several computers. Use when someone says set up Claude Code, audit or fix my set-up, Claude ignores my rules, my CLAUDE.md is too long, my computers don't match, set up a new project or server for Claude, or which skills should I keep."
version: 0.2.0
license: MIT
metadata:
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Setup mastery

Turns a pile of rules, skills and settings into one set-up that behaves the same everywhere. It checks what is there, asks the owner only what the files can't answer, changes one layer at a time and proves each change in a fresh chat.

If `references/our-setup.md` exists, read it first. It holds this owner's decisions, and they win over the defaults here.

## When to use

| Request | Path |
|---|---|
| New to Claude Code, or starting over | Every step |
| "Check my set-up" | Step 1, then report and stop |
| "Claude ignores my rules" | Steps 1, 3 and 8 |
| New project | Step 3, project part, then step 8 |
| New computer or server | Steps 1, 6 and 8 |
| "Too many skills" | Steps 1, 5 and 8 |

Not for writing one new skill, fixing app code, or company-wide admin controls. Say so and name what fits.

## Prereqs

- Claude Code, Python 3.9 or later, and git.
- The owner's yes before changing personal settings, installing anything or publishing.

## Run

> "Check my Claude Code set-up and tell me what to fix first."

> "Set up Claude Code on my server so it matches my laptop."

## Procedure

1. **Look.** Run `python3 scripts/audit.py --project <project>` on every computer in use. With two or more, save one with `--json` and run `--compare` on the other. Then read the instruction files yourself for rules that clash or are out of date. Report in this order: what can't be undone (merges, releases, deletes, exposed keys), then clashing rules, then size and tidiness. **Done:** each computer has a result, and every clash is written down with both lines.
2. **Ask.** Work through [the interview](references/interview.md). Look up facts. Ask only for decisions, one at a time, with a recommendation. **Done:** every decision has an answer, or a default the owner has been told about.
3. **Instructions.** Put each rule in the layer that suits it, using [how it loads](references/how-it-loads.md). Move a rule before deleting it, and show the owner any rule you plan to drop. For a first set-up or more than one computer, copy `assets/rules/` into the owner's private repo, fill in the blanks from the interview, then run `scripts/install_rules.py`. It shows the change before it makes one. **Done:** under 200 lines load in every chat, no rules clash, and every old rule has a new home or a yes to drop it.
4. **Safety.** Follow [safety](references/safety.md). Actions that must wait for a person get a check the computer runs. A sentence in a file is not enough. **Done:** a harmless rehearsal of each blocked action stops, and ordinary work doesn't.
5. **Skills.** Follow [skills](references/skills.md): one master copy, a small core, the rest on call, overlaps settled by a blind test. **Done:** every skill has one home and a reason to load.
6. **Computers and memory.** Follow [computers](references/computers.md) and [the brain](references/brain.md). **Done:** `--compare` shows matching rules and skills, and a fresh chat on each computer finds the same latest decision.
7. **Ways of working.** Agree the path from idea to finished work, and when to use helpers, using [working loop](references/working-loop.md). **Done:** the owner can say which step comes next without asking.
8. **Prove it.** Start a fresh chat and give it three real jobs from the owner's last fortnight. Include one where Claude got it wrong. Compare with how the job went before. **Done:** all three pass, or the failing layer is fixed and all three have been run again.

Change one layer at a time so you can tell what helped. Keep the previous version in git before every change.

## Pitfalls

- **More rules is rarely the fix.** When a rule is ignored, look for one that clashes with it, or a file too long to follow. Then shorten.
- **A passing check is not a working set-up.** `audit.py` sees files, not behaviour. Only step 8 shows behaviour.
- **Stop for a yes** before merging, publishing, deleting, turning off a protection or changing a computer other people use.
- **Other people's material.** Link to courses and docs. Don't copy lessons into the set-up.
- **Secrets.** Report that a key file exists. Never open it or print what's inside.

## Verify

- Run `audit.py` again on every computer. Every "fix" is gone, or the owner chose to leave it.
- In a fresh chat, `/context all` lists the files you expect.
- Someone else can follow the [worked example](examples/example.md) and reach the same result.
- The [test cases](evals/evals.json) pass with the skill and are compared with a run without it.

Going further: [six steps to mastery](references/mastery.md). Where the advice comes from: [sources](references/sources.md).
