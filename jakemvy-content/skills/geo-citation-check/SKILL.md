---
name: geo-citation-check
description: Summarise which assistants mentioned your business, which sources they cited and where an observation is missing.
license: MIT
metadata:
  version: "1.0.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Compare AI citations

Work from the supplied observations. Ask for the business, question, date and engine if they cannot be identified. Record one row per observed answer with engine, date, question, brand mention, whether an actual link points to the business, and other cited domains. Preserve supplied URLs exactly. Plain text mentions do not count as citations. A provider error is missing data. A completed answer that omits the business is an observed absence.

Give the denominator for every count. Compare like questions and retain separate results by engine. For a single snapshot, recommend the next comparable observation. Do not claim a trend, a cause, market share or search traffic from this material. Never invent a source or claim you queried an assistant yourself.
