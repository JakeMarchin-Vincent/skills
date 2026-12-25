# video-studio

Takes a brief to a checked video using the `vs` command line tool.

[See the example](examples/example.md)

## Install

**Claude Code**

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install video-studio@jakemvy
```

**Codex**

```sh
git clone https://github.com/JakeMarchin-Vincent/skills
mkdir -p ~/.agents/skills
cp -R skills/jakemvy-media/skills/video-studio ~/.agents/skills/
```

**Hermes**

```sh
hermes skills install JakeMarchin-Vincent/skills/video-studio
```

You also need [emvy-video-studio](https://github.com/JakeMarchin-Vincent/emvy-video-studio). The public tool is missing its package file, so it does not install by itself yet. Until that is fixed, use this skill for its method and checklists.

## Use

Paste the prompt from the `Run` section of [SKILL.md](SKILL.md).

## Evals

[evals/evals.json](evals/evals.json) holds the cases. No scored model run is published yet.

## License

MIT. See [LICENSE](LICENSE).
