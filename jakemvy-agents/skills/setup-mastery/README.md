# Setup mastery

Get Claude Code working your way, on every computer you use.

It checks your set-up, asks what only you can answer, fixes one layer at a time and tests the result on real jobs. It covers instructions, projects, skills, safety, memory, helpers and working across a laptop and a server.

## Start

> Check my Claude Code set-up and tell me what to fix first.

Checking changes nothing. You say yes before anything is installed or removed.

## Install

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install setup-mastery@jakemvy
```

**Codex**

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill setup-mastery --agent codex --copy --yes
```

Codex can read the method. The checker and guard are for Claude Code.

## What's inside

| Part | Job |
|---|---|
| [SKILL.md](SKILL.md) | The eight steps |
| [audit.py](scripts/audit.py) | Checks one computer, or compares two |
| [guard.py](scripts/guard.py) | Asks before a merge, release, force-push or mass delete |
| [Mastery](references/mastery.md) | Six steps, each passed by doing a real job |

## Tests

See the [change log](CHANGELOG.md) for what was tested and on what.

The guard reads commands. It catches mistakes, but a script can still hide an action from it.

## Sources

Written from our own use, Anthropic's documentation and its public courses. [Full list](references/sources.md). Not affiliated with Anthropic.
