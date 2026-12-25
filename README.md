# jakemvy skills

Use these skills with your AI agent to review customer copy, map a recurring job, prepare a handover or check how people find your website.

Built and used in production at EMVY.

## Try first · Review a customer email

**Before:** “Your order ships Friday. Shipping is free.”

**Order notes:** Friday is an estimate. Shipping costs $12.

**From a Codex run:** “Your order is estimated to dispatch on Friday. Shipping costs $12. Please reply with your delivery address so we can dispatch your order.”

[Review a draft before sending](jakemvy-content/skills/emvy-review/) checks the promises in your copy against the facts you give it. You'll get the lines that need attention and a replacement you can paste into your draft.

You need **Codex, a working model account, Git and Node.js with npx**. In your project, run:

```sh
npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill emvy-review --agent codex --copy --yes
```

Start a fresh Codex session in the same project. Paste:

> $emvy-review Review this customer email. Draft: “Your order ships Friday. Shipping is free. Reply with your delivery address.” Facts: dispatch is estimated for Friday, shipping costs $12, and we need the delivery address before dispatch.

If this caught something you would have sent, a star helps other people find the catalogue.

## Browse by job

| Job | What you get |
| --- | --- |
| [Review a draft before sending](jakemvy-content/skills/emvy-review/) | A verdict, the unsupported wording and a corrected draft. |
| [Brief a writer](jakemvy-content/skills/content-brief/) | A one-page article assignment built from reader questions and source notes. |
| [Audit saved web pages](jakemvy-content/skills/seo-page-audit/) | A local HTML inventory and the first page titles and headings to fix. |
| [Set up Claude Code properly](jakemvy-agents/skills/setup-mastery/) | A checked set-up, one list of fixes, and a stop before merges and releases. |
| [Map a recurring workflow](jakemvy-automation/skills/workflow-mapping/) | Handoffs, active time, waiting time and a small change to try. |
| [Hand over a client project](jakemvy-building/skills/delivery-handover/) | Acceptance status, open tasks and a sign-off request. |
| [Get an app ready for testers](jakemvy-building/skills/app-test-readiness/) | An ordered plan, a spec and tickets. |
| [Map an app end to end](jakemvy-building/skills/product-journey/) | The status of every step and the worst break. |
| [Audit a live web app](jakemvy-building/skills/build-audit/) | A 12 area scorecard and ranked gaps. |
| [Add or review app motion](jakemvy-design/skills/elite-motion/) | A motion map with reduced motion fallbacks. |
| [Research one company](jakemvy-research/skills/account-deep-dive/) | Labelled facts and a map of where you could help. |
| [Find missing internal links](jakemvy-content/skills/internal-link-planner/) | Unreachable pages and a specific place to add each useful link. |
| [Compare AI citations](jakemvy-content/skills/geo-citation-check/) | A per-engine breakdown of mentions, citations and missing observations. |
| [Find Australian business candidates](docs/aus-business-finder/) | A source-linked shortlist. Public beta for Hermes. |
| [Draft an outreach sequence](jakemvy-sales/skills/dusk-outreach-sequencing/SKILL.md) | First-touch email and follow-up drafts from an offer and prospect evidence. Public beta for Hermes. |

## Install in your assistant

Installation differs by harness. Install separately for each one you use.

- **ChatGPT / Codex:** `npx --yes skills@1.9.1 add JakeMarchin-Vincent/skills --skill emvy-review --agent codex --copy --yes` (needs Git and Node.js)
- **Claude Code:** the plugin marketplace below
- **Hermes:** `hermes skills install JakeMarchin-Vincent/skills/aus-business-finder-mv`

Review a skill before installing it. A direct install is not an official catalogue listing or endorsement. Start a fresh session after installing.

## Install in Claude Code

Add the shop once, then install only the skill you want.

```text
/plugin marketplace add JakeMarchin-Vincent/skills
/plugin install setup-mastery@jakemvy
```

Swap `setup-mastery` for any skill name in the catalogue. To get a whole category, use its name, such as `jakemvy-content`. Pick one or the other, or the same skill loads twice.

## Catalogue

| Category | What it covers | Skills |
| --- | --- | --- |
| [jakemvy-agents](jakemvy-agents/) | Set up, run and coordinate AI agents. | [boltz-sesh](jakemvy-agents/skills/boltz-sesh/), [setup-mastery](jakemvy-agents/skills/setup-mastery/) |
| [jakemvy-building](jakemvy-building/) | Specs, tickets, reviews and releases for software. | [delivery-handover](jakemvy-building/skills/delivery-handover/), [app-test-readiness](jakemvy-building/skills/app-test-readiness/), [product-journey](jakemvy-building/skills/product-journey/), [build-audit](jakemvy-building/skills/build-audit/) |
| [jakemvy-design](jakemvy-design/) | UI direction, polish and motion. | [elite-motion](jakemvy-design/skills/elite-motion/) |
| [jakemvy-sales](jakemvy-sales/) | Outreach, pitches and pipeline work. | [dusk-outreach-sequencing](jakemvy-sales/skills/dusk-outreach-sequencing/SKILL.md) |
| [jakemvy-leads](jakemvy-leads/) | Find and qualify prospects. | [aus-business-finder-mv](jakemvy-leads/skills/aus-business-finder-mv/SKILL.md) |
| [jakemvy-content](jakemvy-content/) | Articles, posts, newsletters and SEO. | [emvy-review](jakemvy-content/skills/emvy-review/), [content-brief](jakemvy-content/skills/content-brief/), [seo-page-audit](jakemvy-content/skills/seo-page-audit/), [internal-link-planner](jakemvy-content/skills/internal-link-planner/), [geo-citation-check](jakemvy-content/skills/geo-citation-check/) |
| [jakemvy-automation](jakemvy-automation/) | Browser tasks, schedules and integrations. | [workflow-mapping](jakemvy-automation/skills/workflow-mapping/) |
| [jakemvy-research](jakemvy-research/) | Company, market and topic research. | [account-deep-dive](jakemvy-research/skills/account-deep-dive/) |
| [jakemvy-media](jakemvy-media/) | Images, video and audio. | [video-studio](jakemvy-media/skills/video-studio/) |

## Existing Hermes packages

```sh
hermes skills install JakeMarchin-Vincent/skills/aus-business-finder-mv
hermes skills install JakeMarchin-Vincent/skills/dusk-outreach-sequencing
```

Review a skill before installing it. A direct install is not an official Hermes catalog listing or endorsement. Start a fresh Hermes session after installing.

## Outreach Sequencing

Provide your sender identity, truthful offer, desired recipients and what you know about them. For example: “Draft a first-touch email and optional follow-up for my appointment software. I am Morgan at CedarDesk; here is my offer and prospect brief. Do not send anything.” The skill works from pasted facts; web research is optional when authorised and available. Unknown permission or compliance requirements result in an illustrative **REVIEW REQUIRED — DO NOT SEND** draft.

This is an agent **draft-and-review workflow**, not an autonomous lead database or sending system. It does not require an EMVY account, particular CRM, Convex, Resend, a specific industry or a fixed three-touch cadence. Developers planning live automation should read the [implementation contract](jakemvy-sales/skills/dusk-outreach-sequencing/references/implementation-contract.md) and build a tested sender for their own stack. The [MIT notice](jakemvy-sales/skills/dusk-outreach-sequencing/references/LICENSE.md) applies to this package.

The former nested path `skills/outreach/dusk-outreach-sequencing` contained an unsafe sender example and is replaced by the path above. Existing direct installs should be updated to the new identifier; do not keep running the older sender example.

## Australian Business Finder

Its [MIT notice](jakemvy-leads/skills/aus-business-finder-mv/references/LICENSE.md) covers that package. Invoke `/aus-business-finder-mv` in a new Hermes session for predictable use; natural activation was inconsistent in testing. The [0.4.0 development evaluation](docs/aus-business-finder/EVALUATION-0.4.0.md) and [earlier eight-case evaluation](docs/aus-business-finder/EVALUATION.md) report both sourced candidates and misses. This is a source-linked discovery aid, not a verified directory or a demonstrated improvement over ordinary research.

### Legacy operations document

The EMVY-specific outreach operations document has been removed from the current tree. It was not a portable skill and should be maintained only in an approved private location. **Removing a file from the current branch does not erase its earlier public Git history.** Assess any prior operational disclosure separately.

## Verification

Test the published revision in a clean Hermes installation; local package checks and a synthetic agent trial do not establish performance across models, hosts, jurisdictions or real campaigns. No bundled skill in this repository grants permission to send outreach or change external records.

## Path change (December 2026)

Skills moved from `skills/<name>/` to `jakemvy-<category>/skills/<name>/`.

- `npx skills add JakeMarchin-Vincent/skills --skill <name>` still works. The installer reads the marketplace file and finds each plugin's skills.
- The short Hermes identifier `JakeMarchin-Vincent/skills/<name>` still works. Hermes finds the skill by name anywhere in the repo.
- The long form `JakeMarchin-Vincent/skills/skills/dusk-outreach-sequencing` no longer works. Use the short form.

## What's inside

- `jakemvy-<category>/skills/<name>/`: one skill, with `SKILL.md` (what it does, when to use it, how), `evals/` (the cases that prove it), and `references/` (the fine print, licences, implementation contracts).
- `docs/`: workflow guides and the documentation for tools like the business finder.
- `tools/`: the checkers and linters that run on every change.
- `config/`: local settings and an example file for private strings.

## How it works

1. Install the skill for your assistant (above).
2. Open a fresh session and use it: `/emvy-review` in Hermes, or the skill by name in Codex/ChatGPT or Claude Code.
3. The skill works from the facts you paste. It flags unsupported promises, missing caveats and unsafe steps, and gives a corrected draft.
4. Each skill has test cases in its `evals/` folder. Its change log says what has been run and what happened, where that has been recorded.
5. Every push runs the checks below, so the catalogue stays clean.

## When something goes wrong

- **The skill doesn't trigger.** Start a fresh session and name it directly (`/emvy-review` or the skill name). Check it is installed in the right place for that harness.
- **A path error after the December move.** Use the short form: `JakeMarchin-Vincent/skills/<name>`, not the old nested path.
- **The npx install fails.** It needs Git and Node.js. Without them, use the Claude Code or Hermes route.
- **Something behaves oddly.** Ask your assistant to diagnose it: "figure out what went wrong with the skills in this session." It can read the transcript and tell you what happened.
- **Nothing is sent.** No skill in this repo sends outreach or changes external records on its own. If a draft looks ready to send, check the facts again first.

## Add a skill

[Where does this belong?](docs/workflows/maintain-reusable-work.md) A workflow for sharing skills, tools and evaluations without maintaining duplicate copies.

1. Copy [`_template/`](_template/) to `jakemvy-<category>/skills/<name>/`. Delete the `internal: true` line.
2. Fill in every section of `SKILL.md`. Say in `description` what it does and when to use it, in words people would type.
3. Write at least three cases in `evals/evals.json`.
4. Run the checks below. Get a maintainer's yes before it goes public.

## Checks

CI runs on every push and pull request ([check.yml](.github/workflows/check.yml)):

- `gitleaks` scans for secrets.
- `tools/lint_skills.py` checks frontmatter, names, description length, sections, evals and the marketplace.
- `tools/private_strings.py` blocks IP addresses, real email addresses, home paths and private names.
- `claude plugin validate --strict` checks the marketplace and every plugin.

Run a skill's evals with a logged-in Claude Code CLI: `python3 tools/run_evals.py jakemvy-content/skills/emvy-review`. Each case runs in a fresh session and a second call grades it.

The private-name list never lives in this repo. Locally it sits in `config/private-strings.txt`, which git ignores. CI reads it from the `PRIVATE_STRINGS` secret. See [the example file](config/private-strings.example.txt).

## Other skill collections

For engineering workflows, see [Matt Pocock’s skills](https://github.com/mattpocock/skills). For skills distributed with Hermes, see the [Hermes Agent repository](https://github.com/NousResearch/hermes-agent/tree/main/skills).
