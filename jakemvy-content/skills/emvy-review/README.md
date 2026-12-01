# Review a draft before sending

Check a draft against the facts you supply and get a corrected version you can use.

## Example result

> Revise. “ships Friday” turns an estimate into a promise. “Shipping is free” contradicts the $12 fee. Suggested email: “We expect to dispatch your order on Friday. Shipping is $12. Please reply with your delivery address so we can send it.”

## Try it in Codex

You need Git, Node.js with npx, and Codex with a working model account. Run this from the project where you want the skill installed.

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill emvy-review --agent codex --copy --yes
```

Start a fresh Codex session in that project and paste this prompt.

> $emvy-review Review this customer email. Draft: “Your order ships Friday. Shipping is free. Reply with your delivery address.” Facts: dispatch is estimated for Friday, shipping costs $12, and we need the delivery address before dispatch.

Tested with Codex CLI 0.157.0 on a fictional example. The skill works from the information you provide. The output is a draft for you to review.

## Other agents

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-content@jakemvy
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/emvy-review
```

[Worked example](examples/example.md) · [Eval cases](evals/evals.json) · [Changelog](CHANGELOG.md) · MIT licence. Built and used in production at EMVY.
