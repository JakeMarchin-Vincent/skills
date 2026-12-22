# Where does this belong? A workflow for building in public

Start with the job someone wants to do. Give each piece one maintained home. Make it easy to find from every product, agent and workflow that uses it. Keep the work usable without a particular dashboard, agent runner or model.

## Start with a real change

A report was delivered, but the job said it failed. A second send would be a mistake. Where should the fix go?

- The check that compares a file with its receipt belongs with the delivery code. Add a test for a late receipt.
- The instruction to check the destination before retrying belongs in the relevant skill. Test both a missing receipt and an actual failure.
- The start-to-finish process belongs in the workflow. Link the skill and say who can authorise another send.
- A reusable test of an agent’s judgement belongs with the role. Give it a fictional receipt and check that it pauses instead of sending twice.
- The real receipt stays with the original job. Publish a fictional example, not someone’s messages.

One incident, several useful changes. None requires a copy of the complete system.

## 1. Find the owner before writing

Search projects, existing packages, open and merged changes, issues and prior attempts. Identify the version actually used. If a fix exists, extend it. For each new item ask: **what would have to change if this stopped working?**

| If the answer is… | Maintain here | Show elsewhere by… |
|---|---|---|
| One application | That product’s code, product-only skills, workflows, tests and evaluations | A link from its product page and the catalogue |
| One reusable task | A skill package with instructions, examples and cases | A versioned install or reference, never a hand-edited copy |
| A job involving several steps or roles | The product’s workflow if specific; the shared workflow guide otherwise | Links to the exact skills, tools and handoffs |
| How a department behaves | A workforce template with role, `SOUL.md` example, onboarding, professional standards and evaluations | A workspace instantiates a clean copy of the template and records its source version |
| How knowledge is stored or retrieved | The library that implements memory, search, permissions, correction and deletion | A versioned connector, a sample knowledge base and isolation tests |
| A tool other apps can call | Its implementation package, with inputs, outputs, errors, permissions and tests | An MCP server or other interface pointing to the same implementation |
| One host’s integration | The host adapter beside the shared capability, or an independently maintained plugin if separately installed | A compatibility table and link to that exact release |
| A reusable UI, media renderer or evaluator | The existing library or the product it came from until reuse is proved | A pinned dependency and integration test in each consumer |
| An experiment or failed fix | Beside the thing tested, with baseline, method, result, limits and decision | A short public write-up linking the tested version |

**Split a project only when it needs separate installation, release timing, access or ownership.** A second real consumer is a reason to consider extracting a common part, not to move everything. Keep product wording, permissions and data rules local. If separate copies are required by an installer, generate them from the original, record its revision and check for differences.

## 2. Record the minimum someone needs

Use the existing README, workflow or package metadata. Do not start a parallel database. Add only missing fields. Use a stable ID that does not change when a display name changes.

```text
ID and purpose:
Owner and maintained source:
Version tested and date:
Inputs, permissions and safe sample:
Steps and decisions, in order:
Dependencies, versions and known consumers:
Output and receiving check:
Failure, retry and rollback:
Evaluation cases, limits and result link:
Supported hosts with evidence for each:
Release or draft link; replaces / replaced by:
```

A public entry must make sense without any private link. Keep a restricted cross-reference for private consumers. Derive “used by” from actual dependency records where possible. If there is no index, search the stable ID across known consumers before changing it. A floating branch link helps browsing; use an exact commit or release for proof.

## 3. Keep the method independent of the host

Write the job once: required inputs, permitted actions, expected output and what to do when something is missing. Put each host’s setup and tool calls in a small adapter. Do not force every package to support every host.

For example, the same analysis might run as a plain skill, in a Hermes plugin, in a ChatGPT app through an MCP server, or inside a product. MCP is a way for an app to call a tool. It is not the analysis itself. Keep client setup, authentication and interface details separate. Record each combination as untested, tested with limits, supported or retired. A working connection is not a successful task. Check an ordinary job, a denied action and a failed dependency on each claimed host. If a host cannot run workers in the background, say so and run sequentially.

## 4. Save, check and release

| When | Who | What changes |
|---|---|---|
| A request arrives | Lead | Find the existing issue and owner. Capture the desired outcome, scope, limits and what would prove it. Park ideas without starting builds. |
| A useful step works | Author | Commit the smallest coherent change with its test and example. Before the first public push, check every file and commit for rights, private data, secrets and misleading claims. A draft pull request is public too. |
| Before handoff or session end | Author | Push the authorised safe branch, link the issue and open or update one review. If not cleared, preserve privately and name the blocker. Include failed checks. |
| Behaviour changes | Maintainer | Change the version, examples, compatibility notes and cases together. List affected consumers and test the failing case plus an ordinary one. |
| Before merge | Independent reviewer | Try the exact revision in a clean environment. Check expected output, permissions, a failure, recovery, links and affected consumers. Request corrections on the same change. |
| After authorised merge | Release owner | Verify the default branch. For installable changes tag a release and document migration and rollback. Verify public access without signing in and test the documented install. Merging does not deploy an app. |
| A consumer upgrades | Consumer owner | Update its pinned reference in a separate reviewed change. Test the real journey and record the installed or deployed version. Leave other consumers on their last working version until checked. |
| A package is replaced | Maintainer | Add a replacement link, migration example and support boundary. Keep old versions reachable. Do not delete based on age. |

Use a patch version for compatible fixes, minor for new compatible behaviour and major for a breaking change. Record documentation-only corrections by commit. Track source, tested, released and running versions separately. If a lookup fails, retain the last verified observation with its date and mark current status unknown.

## 5. Evaluate the right thing

Keep tests nearest to what they judge. An evaluation runner can be shared; the standard for a good answer belongs to the domain. Example: a fictional marking assistant.

| Question | Evidence belongs with |
|---|---|
| Did it return a valid result? | Function tests in the application |
| Did it apply the rubric and cite only evidence in the sample? | Marking skill cases, approved examples and scoring rules in the education product |
| Did it stop for teacher review and reopen the same draft? | Product workflow checks |
| Does the general reviewer spot missing evidence in different jobs? | Reviewer role evaluations in the workforce template |
| Can the same test run under two hosts? | Shared evaluator and host adapter checks |
| May this particular agent do this job here? | A scoped qualification record for that specific version and workspace, not a global badge |

Version the skill, role instructions, rubric, sample set, model, tools and host used. Keep development examples separate from unseen assessment cases. Record baseline, actual output, independent judgement, failures and limitations. Publish reproducible synthetic cases and permitted summaries. Keep private submissions, hidden answer keys and identifiable records out. A prompt suite is not a passing result. If one input changes, flag affected claims for recheck, not the entire workforce.

## 6. Keep the catalogue current

On a proposed change, check links, install paths, versions, duplicate IDs, changed dependencies, private strings and tests. After release, refresh the entry from the confirmed release. The dashboard reads this information; it does not own another editable copy. On ordinary review rounds inspect only exceptions: broken links, stale references, missing owners, unsupported claims, failed installs and waiting upgrades. Report each with one owner and next step. Do not auto-upgrade, auto-publish or open a second ticket for an existing problem.

### Run the documentation check

From the catalogue root with Python 3.12 or later:

```sh
python3 tools/check_docs.py .
python3 -m unittest discover -s tests
```

The existing test job runs this check on proposed changes. It checks common Markdown file links and images in a stationary checkout. It skips symbolic links. It cannot prove a heading exists, an external page loads or an installation works.

For a retirement review, run `python3 tools/check_docs.py . --retired /path/to/retired.txt`. Supply one `owner/repository` per line outside the checkout. Keep private names and the resulting report local. Scan non-Markdown configuration and deployment settings separately. Test the replacement instructions in a clean project before retiring the old source.

### Worked example: map a workflow, then review the explanation

1. Start with a fictional order enquiry. The promised dispatch date is an estimate; approval is required before replying.
2. Use [workflow mapping](https://github.com/JakeMarchin-Vincent/skills/blob/c18c53f44080ef70d82d8f596a9d0dbd95d64eab/jakemvy-automation/skills/workflow-mapping/SKILL.md) to identify the handoff and missing confirmation. The output is a map, not an email.
3. Write a draft explanation from those facts. Use [copy review](https://github.com/JakeMarchin-Vincent/skills/blob/c18c53f44080ef70d82d8f596a9d0dbd95d64eab/jakemvy-content/skills/emvy-review/SKILL.md) to reject any promise that turns the estimate into a guarantee. Keep the corrected draft unsent.
4. Check that the map still shows the approval step and the draft preserves uncertainty. If a skill changes, run the same example against the proposed version. Keep the previous version if either check fails.

This is a worked procedure, not a claim that the combined run passed. To reuse this guide itself, link to it from the owning project. Improve the guide here rather than copying the text into each project.
