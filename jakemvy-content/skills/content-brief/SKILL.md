---
name: content-brief
description: Use when briefing a writer on an article or guide.
license: MIT
metadata:
  version: "1.1.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Brief a writer

Turn one reader question and the user's source notes into a one-page assignment a writer can draft from. The output is a brief, not the article.

## When to use

- Before commissioning an article, guide, help page or FAQ answer.
- The user has a reader question plus some evidence: support enquiries, a search report, customer feedback or their own notes.
- Not for writing the article itself. Not for keyword research from nothing.

## Prereqs

- The reader and the question they need answered. If missing, ask once.
- What prompted the piece: repeated enquiries, a search report, feedback, or an editorial hunch. Label which.
- Source notes, prices, policies or examples. Keep sample sizes and time windows exactly as given.

## Run

> Brief a writer on an article answering "How long does a lamp rewire take?" Prompt: 14 enquiries in October asked this. Notes: standard rewire is 3 working days, antique lamps 5-7, we quote after inspection, drop-off Mon-Fri.

## Procedure

1. **Pin the reader.** One reader, the decision they face and the exact question. **Done:** one sentence a writer could repeat back.
2. **Name the trigger and its strength.** State what prompted the piece with its numbers and window ("14 enquiries, October"). One inbox is not search volume. **Done:** the evidence is described at its true size.
3. **Draft the spine.** A working headline, a two-sentence opening that answers the question, and up to four sections. **Done:** the opening answers the question without the rest of the article.
4. **Assign evidence.** Under each section, list the fact or example that belongs there, from the notes. Mark gaps in the section where they matter: "Missing: price range for antique lamps". **Done:** every section has evidence or a named gap.
5. **Find the first-hand detail.** The one thing only this business can say: a real case, a number from their work, a photo they can take. **Done:** one named detail, or "none supplied, ask the owner".
6. **Close with one next action** for the reader, matched to their situation. **Done:** one action.

## Output

```text
Reader: <who> deciding <what>
Question: <exact question>
Why now: <trigger, with numbers and window>

Working headline: <headline>
Opening (2 sentences): <answer first>

Sections
1. <heading> - evidence: <fact from notes> | missing: <gap>
2. ...

First-hand detail: <the detail>
Reader's next step: <one action>
Open questions for the owner: <list, or none>
```

## Pitfalls

- Inventing prices, turnaround times, policies or statistics to fill a gap. Flag the gap instead.
- Inflating the evidence. "Customers often ask" is not "14 enquiries in October".
- Writing the article. Stop at the brief.
- More than four sections. If it needs more, it is two articles.

## Verify

- Every fact in the brief appears in the user's notes.
- Each gap sits under the section that needs it.
- Eval cases: [evals/evals.json](evals/evals.json).
