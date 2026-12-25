# Find missing internal links

Find pages a visitor cannot reach from the homepage and suggest links that fit the surrounding copy.

## Example result

> /warranty is unreachable and has no incoming link. On /repairs, link “90-day warranty” to /warranty. A visitor can then reach it in two clicks from home.

## Try it in Codex

You need Git, Node.js with npx, and Codex with a working model account. Run this from the project where you want the skill installed.

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill internal-link-planner --agent codex --copy --yes
```

Start a fresh Codex session in that project and paste this prompt.

> $internal-link-planner Our complete site has /, /repairs, /prices and /warranty. Home links to /repairs. /repairs links to /prices. /prices links to /repairs. /warranty has no links. The repairs page says “Repairs include a 90-day warranty.” Find the missing link and show where it goes.

Tested with Codex CLI 0.157.0 on a fictional example. The skill works from the information you provide. The output is a draft for you to review.

## Other agents

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-content@jakemvy
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/internal-link-planner
```

[Worked example](examples/example.md) · [Eval cases](evals/evals.json) · [Changelog](CHANGELOG.md) · MIT licence. Built and used in production at EMVY.
