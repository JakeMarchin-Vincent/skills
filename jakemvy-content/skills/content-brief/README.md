# Brief a writer

Turn a reader question and source notes into a one-page assignment a writer can draft from.

## Example result

> Reader: someone booking a first repair. Lead with the bike and the lock key. Support saw 8 of 25 enquiries ask this last week. End with booking an inspection; leave turnaround times out until confirmed.

## Try it in Codex

You need Git, Node.js with npx, and Codex with a working model account. Run in your project.

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill content-brief --agent codex --copy --yes
```

Start a fresh Codex session in that project and paste this prompt.

> $content-brief Brief a writer for our bicycle workshop. First-time customers ask what to bring for a repair. Last week 8 of 25 enquiries asked this. Our intake sheet says bring the bike and the key for any fitted lock. Customers can book an inspection online. We have no confirmed turnaround times.

## Other agents

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-content@jakemvy
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/content-brief
```

[Worked example](examples/example.md) · [Eval cases](evals/evals.json) · [Changelog](CHANGELOG.md) · MIT licence. Built and used in production at EMVY.
