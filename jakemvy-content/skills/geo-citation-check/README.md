# Compare AI citations

Summarise which assistants mentioned your business, which sources they cited and where an observation is missing.

## Example result

> Two of three engines returned answers. A mentioned Finch and cited a directory. B linked to the business. C is unknown. One of two completed answers linked to Finch. Repeat the same question before drawing a trend.

## Try it in Codex

You need Git, Node.js with npx, and Codex with a working model account. Run this from the project where you want the skill installed.

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill geo-citation-check --agent codex --copy --yes
```

Start a fresh Codex session in that project and paste this prompt.

> $geo-citation-check Compare this fictional snapshot for Finch Repairs on 12 November. Same question on all three assistants: Who repairs lamps locally? Engine A named Finch Repairs but linked only to directory.example. Engine B linked to https://finch.example/repairs. Engine C timed out. What can we report?

Tested with Codex CLI 0.157.0 on a fictional example. The skill works from the information you provide. The output is a draft for you to review.

## Other agents

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-content@jakemvy
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/geo-citation-check
```

[Worked example](examples/example.md) · [Eval cases](evals/evals.json) · [Changelog](CHANGELOG.md) · MIT licence. Built and used in production at EMVY.
