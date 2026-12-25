# Audit saved web pages

Read a folder of saved HTML pages and prioritise visible page-title, heading and description issues.

## Example result

> repairs.html and prices.html both use “Lamp workshop”. prices.html is missing its H1. Give the pages distinct titles and add a clear pricing heading.

## Try it in Codex

You need Python 3, Git, Node.js with npx, and Codex with a working model account. The quick start uses an offline, fictional two-page site. Run in your project.

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill seo-page-audit --agent codex --copy --yes
```

Start a fresh Codex session in that project and paste this prompt.

> $seo-page-audit Run the built-in sample audit. Which pages share a title, which page lacks a main heading, and what two fixes should the shop make first?

## Other agents

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-content@jakemvy
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/seo-page-audit
```

[Worked example](examples/example.md) · [Eval cases](evals/evals.json) · [Changelog](CHANGELOG.md) · MIT licence. Built and used in production at EMVY.
