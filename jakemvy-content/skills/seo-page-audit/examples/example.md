# Example

The audit JSON below is real output of `python3 audit.py --sample`. The summary under it is the expected answer in the skill's format, hand-checked against the JSON. It is not a recorded model run.

```json
{"prices.html": {"title": ["Lamp workshop"], "h1": [], "description": []},
 "repairs.html": {"title": ["Lamp workshop"], "h1": ["Lamp repairs"], "description": ["Lamp repairs and rewiring at the workshop."]}}
```

```text
Pages checked: 2

Shared titles: "Lamp workshop" on prices.html, repairs.html
Heading issues: prices.html - no h1
Missing descriptions: prices.html

Fix first
1. prices.html: new title -> "Lamp repair prices | Lamp workshop"
2. prices.html: add h1 -> "Lamp repair prices"

Re-check: python3 audit.py <folder>
```
