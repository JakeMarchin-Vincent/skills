# Skills

## One master

Keep skills in one git repo and install from it. Two hand-kept copies will drift. `audit.py` shows how many homes skills load from, and `--compare` lists the ones that differ.

When copies differ, read both. The newer file isn't always the better one. Merge the good parts into the master, then replace the copies.

## Core or on call

| Group | Test | Where |
|---|---|---|
| Core | Used most weeks, in most projects | Personal skills |
| Project | Only makes sense in one project | That project's `.claude/skills/` |
| By name | Has side effects, or is rarely needed | Add `disable-model-invocation: true` |
| Stored | Good, but not needed now | The master repo, not installed |

Trimming means it stops loading. Nothing useful gets deleted.

## Which of two is better

1. Pick three to five real past jobs, including one that should not trigger either skill.
2. Run each job with skill A, with skill B and with neither, in fresh chats on the same model. Three runs each if the results vary.
3. Score facts with a script. For design and words, show the owner the results in random order with no labels.
4. Compare quality first, then time and cost. Small gaps are noise.
5. Keep the winner, fold in what the other did better, and run the jobs again.
6. If neither beats no skill, store both.

## Writing one

- The description decides whether it fires: what it does, then the words people really say.
- Under 500 lines. Steps with a check on each. Detail in linked files.
- Put mistakes you've seen under pitfalls. They're usually the most useful lines.
- Do a job by hand twice before turning it into a skill.
- Three test cases at least: a normal request, one with something missing, one it should hand on.

## Publishing

In a Claude Code marketplace, people install plug-ins. A plug-in with five skills installs all five. For single installs, give each skill its own plug-in entry. Offer bundles as an extra.
