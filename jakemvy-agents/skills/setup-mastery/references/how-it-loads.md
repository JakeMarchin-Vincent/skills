# How Claude Code loads things

Checked 25 December 2026. Recheck after a big release.

```
Every chat   ~/.claude/CLAUDE.md  +  project CLAUDE.md or AGENTS.md  +  memory index  +  skill names
On a match   .claude/rules/ with paths:   skill body when used
On request   files, docs, connectors, past decisions
Always run   hooks and permission rules, whatever the model decides
```

## Which layer

| What it is | Where it goes |
|---|---|
| True in every chat, changes behaviour | Personal `CLAUDE.md` |
| True for one project | That project's `AGENTS.md` |
| True for some files only | `.claude/rules/` with `paths:` |
| A way of doing a job | A skill |
| Must happen every time, no exceptions | A hook or a permission rule |
| A decision, and why | The shared brain, one page per topic |
| Can be read from the code | Nowhere. Delete it |

## Limits that matter

- Aim for under 200 lines per instruction file. Imports with `@` are tidy but still load in full, up to four files deep.
- Only the first 200 lines or 25 KB of `MEMORY.md` load. One line per memory, detail in its own file.
- Skill names and descriptions share about 1% of the context. When they overflow, the least-used skills lose their descriptions first.
- After a long chat is summarised, each used skill keeps its first 5,000 tokens. Put the rules that matter near the top.

## Sharing one project file with Codex

Claude reads `AGENTS.md` by itself only when there is no `CLAUDE.md`. If both exist, make the first line of `CLAUDE.md` `@AGENTS.md` and keep only Claude-specific lines under it.

## Writing a rule that gets followed

- Say what to do and how to tell it was done. "Run `npm test` before a commit" beats "test properly".
- Name the replacement when you ban something.
- One plain statement. Capitals and repetition make Claude over-apply a rule.
- Delete a line and run a real job. If nothing changes, it wasn't earning its place.
