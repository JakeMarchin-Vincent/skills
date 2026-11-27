# jakemvy skills

Use these skills with your AI agent to review customer copy, map a recurring job, prepare a handover or check how people find your website.

## Try first · Review a customer email

**Before:** “Your order ships Friday. Shipping is free.”

**Order notes:** Friday is an estimate. Shipping costs $12.

**From a Codex run:** “Your order is estimated to dispatch on Friday. Shipping costs $12. Please reply with your delivery address so we can dispatch your order.”

[Review a draft before sending](skills/emvy-review/) checks the promises in your copy against the facts you give it. You'll get the lines that need attention and a replacement you can paste into your draft.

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
| [Review a draft before sending](skills/emvy-review/) | A verdict, the unsupported wording and a corrected draft. |
| [Brief a writer](skills/content-brief/) | A one-page article assignment built from reader questions and source notes. |
| [Audit saved web pages](skills/seo-page-audit/) | A local HTML inventory and the first page titles and headings to fix. |
| [Map a recurring workflow](skills/workflow-mapping/) | Handoffs, active time, waiting time and a small change to try. |
| [Hand over a client project](skills/delivery-handover/) | Acceptance status, open tasks and a sign-off request. |
| [Find missing internal links](skills/internal-link-planner/) | Unreachable pages and a specific place to add each useful link. |
| [Compare AI citations](skills/geo-citation-check/) | A per-engine breakdown of mentions, citations and missing observations. |
| [Find Australian business candidates](docs/aus-business-finder/) | A source-linked shortlist. Public beta for Hermes. |
| [Draft an outreach sequence](skills/dusk-outreach-sequencing/SKILL.md) | First-touch email and follow-up drafts from an offer and prospect evidence. Public beta for Hermes. |

## Existing Hermes packages

```sh
hermes skills install JakeMarchin-Vincent/skills/aus-business-finder-mv
hermes skills install JakeMarchin-Vincent/skills/skills/dusk-outreach-sequencing
```

Review a skill before installing it. A direct install is not an official Hermes catalog listing or endorsement. Start a fresh Hermes session after installing.

## Outreach Sequencing

Provide your sender identity, truthful offer, desired recipients and what you know about them. For example: “Draft a first-touch email and optional follow-up for my appointment software. I am Morgan at CedarDesk; here is my offer and prospect brief. Do not send anything.” The skill works from pasted facts; web research is optional when authorised and available. Unknown permission or compliance requirements result in an illustrative **REVIEW REQUIRED — DO NOT SEND** draft.

This is an agent **draft-and-review workflow**, not an autonomous lead database or sending system. It does not require an EMVY account, particular CRM, Convex, Resend, a specific industry or a fixed three-touch cadence. Developers planning live automation should read the [implementation contract](skills/dusk-outreach-sequencing/references/implementation-contract.md) and build a tested sender for their own stack. The [MIT notice](skills/dusk-outreach-sequencing/references/LICENSE.md) applies to this package.

The former nested path `skills/outreach/dusk-outreach-sequencing` contained an unsafe sender example and is replaced by the flat Hermes-discoverable path above. Existing direct installs should be updated to the new identifier; do not keep running the older sender example.

## Australian Business Finder

Its [MIT notice](skills/aus-business-finder-mv/references/LICENSE.md) covers that package. Invoke `/aus-business-finder-mv` in a new Hermes session for predictable use; natural activation was inconsistent in testing. The [0.4.0 development evaluation](docs/aus-business-finder/EVALUATION-0.4.0.md) and [earlier eight-case evaluation](docs/aus-business-finder/EVALUATION.md) report both sourced candidates and misses. This is a source-linked discovery aid, not a verified directory or a demonstrated improvement over ordinary research.

### Legacy operations document

The EMVY-specific outreach operations document has been removed from the current tree. It was not a portable skill and should be maintained only in an approved private location. **Removing a file from the current branch does not erase its earlier public Git history.** Assess any prior operational disclosure separately.

## Verification

Test the published revision in a clean Hermes installation; local package checks and a synthetic agent trial do not establish performance across models, hosts, jurisdictions or real campaigns. No bundled skill in this repository grants permission to send outreach or change external records.

## Other skill collections

For engineering workflows, see [Matt Pocock’s skills](https://github.com/mattpocock/skills). For skills distributed with Hermes, see the [Hermes Agent repository](https://github.com/NousResearch/hermes-agent/tree/main/skills).
