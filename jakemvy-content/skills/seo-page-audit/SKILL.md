---
name: seo-page-audit
description: Read a folder of saved HTML pages and prioritise visible page-title, heading and description issues.
license: MIT
metadata:
  version: "1.0.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Audit saved web pages

Use this when the user supplies local HTML pages or asks to run the built-in sample. Locate audit.py beside this SKILL.md. For the demo run python3 audit.py --sample from the skill directory. For real work run python3 audit.py DIRECTORY, with the user's folder as DIRECTORY. The script reads local .html and .htm files and prints JSON. It does not fetch URLs.

Use exact filenames and values from the JSON. Start with missing or repeated titles, then unclear headings and absent descriptions. Count duplicate titles case-insensitively and show which pages share them. A missing description is an editorial opportunity, not proof of a ranking penalty. A hidden or JavaScript-rendered element may differ from the saved source. Prioritise two repairs and name a check to repeat after editing. Do not claim you measured search rankings, traffic or site speed.
