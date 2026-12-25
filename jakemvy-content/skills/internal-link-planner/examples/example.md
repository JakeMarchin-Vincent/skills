# Example

Expected output for the `Run` prompt, written to the skill's output format. Hand-checked against the input. Not a recorded model run.

```text
Pages: 8  Links: 5  Complete list: unknown

Unreachable from home: Contact, Post B, Lamp repair guide
Orphans (no incoming links): Contact, Post B
Lamp repair guide is unreachable but not an orphan: Post B links to it.
Deeper than 3 clicks: none

Suggested links
1. Home -> Contact, anchor "Contact us"
   Why: visitors look for contact details from the homepage. Proposed: footer link "Contact us".
2. Blog -> Post B, anchor "<Post B title>"
   Why: Blog lists posts; Post B is missing from it. Proposed: add to the post list.
3. Services -> Lamp repair guide, anchor "how lamp repairs work"
   Why: someone reading Services wants to know the process. Proposed: "Read how lamp repairs work."

After the changes: Contact unreachable -> 1 click, Post B unreachable -> 2, Lamp repair guide unreachable -> 2
```
