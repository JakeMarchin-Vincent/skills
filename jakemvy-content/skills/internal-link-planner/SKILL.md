---
name: internal-link-planner
description: Use when finding unreachable pages and missing links.
license: MIT
metadata:
  version: "1.1.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Find missing internal links

Build a link map from the user's list of pages and links. Find pages a visitor can't reach from the homepage, then suggest links that fit the copy around them. Planning only: it never edits the website.

## When to use

- The user supplies pages and the links between them, from a crawl export, a sitemap plus nav, or a hand-written list.
- They ask what is orphaned, what is buried, or where to add internal links.
- Not for crawling a live site. Ask for the list instead.

## Prereqs

- A list of pages, with the homepage marked.
- Directed links: "A links to B". If only a sitemap is given, say links are unknown and ask for them.
- Page copy, if they want anchor sentences quoted from real text.

## Run

> Home links to Services and Blog. Services links to Pricing. Blog links to Post A. Pages also exist: Contact, Post B, Lamp repair guide. Post B links to Lamp repair guide. Which pages can't be reached and where should I add links?

## Procedure

1. **Build the graph.** One node per page, one directed edge per link. Start at the homepage. **Done:** every page in the input is a node.
2. **Measure depth.** Shortest click path from home to each page. **Done:** each page has a click count or "unreachable".
3. **Separate the two problems.** Unreachable: no path from home. Orphan: no incoming internal links at all. A page can be one, both or neither. **Done:** two lists.
4. **Suggest links.** For each unreachable or orphan page, and any page more than 3 clicks deep: source page, destination, anchor text and why a visitor would click. Quote a source sentence only if it appears in the input. Otherwise write a short new sentence and label it `proposed`. **Done:** every problem page has at least one suggestion.
5. **Recalculate.** Apply the suggestions to the graph and give the new click depths. **Done:** a before and after for each affected page.
6. **State the limit.** If the list may be partial, say the results are a sample. **Done:** stated, or the user confirmed the list is complete.

## Output

```text
Pages: <n>  Links: <n>  Complete list: <yes/unknown>

Unreachable from home: <pages>
Orphans (no incoming links): <pages>
Deeper than 3 clicks: <pages>

Suggested links
1. <source> -> <destination>, anchor "<text>"
   Why: <reason a visitor clicks>. Sentence: "<quoted>" or proposed: "<new>"

After the changes: <page> <before> -> <after> clicks
```

## Pitfalls

- Treating orphan and unreachable as the same thing. A page linked only from another unreachable page is unreachable but not an orphan.
- Inventing links that weren't in the input.
- Quoting copy that wasn't supplied. Label new sentences `proposed`.
- Linking for the sake of it. Each link needs a reason a person would follow it.

## Verify

- Re-walk the graph from home with the suggested links added. Every page should be reachable.
- Eval cases: [evals/evals.json](evals/evals.json).
