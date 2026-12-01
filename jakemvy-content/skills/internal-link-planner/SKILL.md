---
name: internal-link-planner
description: Find pages a visitor cannot reach from the homepage and suggest links that fit the surrounding copy.
license: MIT
metadata:
  version: "1.0.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Find missing internal links

Use the supplied list of pages, existing directed links, and any supplied page copy. Build a directed graph using the homepage as the start. Count clicks along the shortest path. A page with no path from home is unreachable. A page with no incoming internal links is an orphan; the two conditions can differ. Treat a partial list as a sample, and state that limit.

For each proposed fix give the source, destination, anchor text and why a visitor would follow it. Quote a source sentence only if it appears in the input. Otherwise suggest a short new sentence or related link and label it proposed. Recalculate the affected paths after the suggested edits. Do not change the website.
