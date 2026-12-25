# app-test-readiness

Takes a messy live app to an ordered plan, spec and tickets for real testing.

[See the example](examples/example.md)

## Install

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install app-test-readiness@jakemvy
```

**Codex**

```sh
git clone https://github.com/JakeMarchin-Vincent/skills
mkdir -p ~/.agents/skills
cp -R skills/jakemvy-building/skills/app-test-readiness ~/.agents/skills/
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/app-test-readiness
```

Start a fresh session after installing. The Claude Code steps were tested on 25 December 2026. The Codex and Hermes steps were not.

## Use

Paste the prompt from the `Run` section of [SKILL.md](SKILL.md).

## Evals

[evals/evals.json](evals/evals.json) holds the cases. The [change log](CHANGELOG.md) says what was tested and what it showed.

## License

MIT. See [LICENSE](LICENSE). Written at EMVY.
