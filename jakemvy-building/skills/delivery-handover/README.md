# Prepare a client handover

Turn delivery notes into a short handover with acceptance evidence, open work and a sign-off request.

## Example result

> Booking form — demonstrated by a test booking and confirmation. Weekly CSV — awaiting evidence; Lee to run it Monday. Sign-off pending from Priya. Ask Priya to review the booking confirmation now and confirm the export once Lee supplies the CSV.

## Try it in Codex

You need Git, Node.js with npx, and Codex with a working model account. Run this from the project where you want the skill installed.

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill delivery-handover --agent codex --copy --yes
```

Start a fresh Codex session in that project and paste this prompt.

> $delivery-handover Prepare a handover. We promised a booking form and a weekly CSV export. Our tester submitted a booking and received the confirmation. The export has never been run. Priya owns client sign-off. Lee can run the export on Monday. Nobody has signed off.

Tested with Codex CLI 0.157.0 on a fictional example. The skill works from the information you provide. The output is a draft for you to review.

## Other agents

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-building@jakemvy
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/delivery-handover
```

[Worked example](examples/example.md) · [Eval cases](evals/evals.json) · [Changelog](CHANGELOG.md) · MIT licence. Built and used in production at EMVY.
