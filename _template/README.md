# your-skill-name

One line on what it does.

[See the worked example](examples/example.md)
<!-- Replace with a short screen recording of a real run. Keep it under 5 MB. -->

## Install

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install jakemvy-<category>@jakemvy
```

**Codex**

```sh
git clone https://github.com/JakeMarchin-Vincent/skills
cp -R skills/jakemvy-<category>/skills/your-skill-name ~/.codex/skills/
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/your-skill-name
```

Start a fresh session after installing.

## Use

Paste the prompt from the `Run` section of [SKILL.md](SKILL.md).

## Evals

[evals/evals.json](evals/evals.json) holds at least three cases. Each has a prompt and what a good answer must and must not do.

## License

MIT. See [LICENSE](LICENSE). Built and used in production at EMVY.
