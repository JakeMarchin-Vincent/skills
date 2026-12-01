# Map a workflow

Turn a description of recurring work into a handoff map and one measurable improvement.

## Example result

> Email request → coordinator copies details → manager approves → coordinator emails quote. Copying costs 20 × 6 minutes = 120 minutes per week. The approval wait is up to one business day per request. Trial a form that feeds the sheet and compare minutes spent entering the next 20 requests. Keep manager approval.

## Try it in Codex

You need Git, Node.js with npx, and Codex with a working model account. Run this from the project where you want the skill installed.

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill workflow-mapping --agent codex --copy --yes
```

Start a fresh Codex session in that project and paste this prompt.

> $workflow-mapping Every week our coordinator gets 20 quote requests by email and spends 6 minutes each copying them into a sheet. A manager approves each request in a daily batch. Approval takes up to one business day. Then the coordinator emails the quote. Map this and suggest one small change.

Tested with Codex CLI 0.157.0 on a fictional example. The skill works from the information you provide. The output is a draft for you to review.

## Other agents

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-automation@jakemvy
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/workflow-mapping
```

[Worked example](examples/example.md) · [Eval cases](evals/evals.json) · [Changelog](CHANGELOG.md) · MIT licence. Built and used in production at EMVY.
