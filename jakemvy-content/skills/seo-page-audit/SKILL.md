---
name: seo-page-audit
description: Use when auditing saved HTML pages for titles and headings.
license: MIT
metadata:
  version: "1.1.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Audit saved web pages

Read a folder of saved HTML pages with the bundled `audit.py` and rank the visible title, heading and description problems. Offline only: it reads local files and never fetches a URL.

## When to use

- The user has saved `.html` or `.htm` pages, or wants to try the built-in sample.
- They ask which pages share a title, lack a main heading or have no description.
- Not for live crawling, rankings, traffic, speed or backlinks. Say so if asked.

## Prereqs

- Python 3, with no extra packages.
- A local folder of saved pages, or nothing for the sample.

## Run

> Run the built-in sample audit. Which pages share a title, which page lacks a main heading, and what two fixes should the shop make first?

## Procedure

1. **Run the script.** From this skill's folder: `python3 audit.py --sample` for the demo, or `python3 audit.py <folder>` for real pages. **Done:** you have the JSON output. If it errors, show the error and stop.
2. **Find duplicate titles.** Compare titles case-insensitively and list which files share each one. **Done:** every shared title is listed with its files.
3. **Find heading problems.** Pages with no `h1`, more than one `h1`, or an `h1` that doesn't say what the page is. **Done:** each page is clear or named with its problem.
4. **Find missing descriptions.** List pages with no meta description. **Done:** listed.
5. **Rank two repairs.** Missing or repeated titles first, then headings, then descriptions. Write each repair with the exact file and a suggested value. **Done:** two repairs, each with file and new text.
6. **Name the re-check.** Tell the user to re-save the pages and run the same command. **Done:** the command is in the answer.

## Output

```text
Pages checked: <n>

Shared titles: "<title>" on <file>, <file>
Heading issues: <file> - no h1
Missing descriptions: <files>

Fix first
1. <file>: <change> -> "<suggested value>"
2. <file>: <change> -> "<suggested value>"

Re-check: python3 audit.py <folder>
```

## Pitfalls

- Using any value not in the JSON. Quote filenames and values exactly.
- Calling a missing description a ranking penalty. It's an editorial gap.
- Trusting saved source for content that JavaScript renders. Say the live page may differ.
- Claiming you measured rankings, traffic or speed.

## Verify

- Run `python3 audit.py --sample`. It should show `prices.html` and `repairs.html` sharing the title "Lamp workshop", and `prices.html` with no `h1`.
- Eval cases: [evals/evals.json](evals/evals.json).
