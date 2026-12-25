---
name: emvy-review
description: Use when checking a draft's claims before it is sent.
license: MIT
metadata:
  version: "1.1.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Review a draft before sending

Check a customer email, short proposal or web copy against the facts the user supplies. Return a verdict, the wording that needs to change and a corrected draft. This skill reviews pasted text only. It does not send anything or open other systems.

## When to use

- Someone has a draft and the facts it must respect: an order note, a price list, a policy, a spec.
- They ask "is this ok to send", "check this email", "does this promise too much".
- Not for writing from scratch. Not for layout or design review: you only see the text.

## Prereqs

- The draft, pasted.
- The facts it must match. If none are given, ask once. If the user has no facts, review only for internal contradictions and vague promises, and say that limit.
- Who reads it and what they should do next. Infer this from the draft when it is obvious.

## Run

> Review this customer email. Draft: "Your order ships Friday. Shipping is free. Reply with your delivery address." Facts: dispatch is estimated for Friday, shipping costs $12, and we need the delivery address before dispatch.

## Procedure

1. **Match claims to facts.** List every number, date, price, promise, guarantee and contact detail in the draft. Pair each with the supplied fact that supports it, contradicts it, or is missing. **Done:** every claim is paired or marked "no evidence supplied".
2. **Pick the verdict.** `Send` if nothing material is wrong. `Revise` if wording overstates or contradicts a fact and you can fix it from the input. `Hold` if a fix needs a fact only the user has. **Done:** one verdict, one line on why.
3. **Write the findings.** Quote the exact words that change what the reader would believe or do. Name the fact each one conflicts with, or label the evidence missing. Skip style nits that don't change meaning. **Done:** each finding has a quote and a reason.
4. **Write the replacement.** Fix only what the findings require. Keep correct details, length and the author's tone. Every number, date, promise and contact detail must trace to the input. **Done:** a reader of the new draft can't be misled by anything in it.
5. **Give one next action.** For example, "confirm the courier cut-off before sending". **Done:** one action, not a list.

## Output

```text
Verdict: Revise. <one line why>

Findings
1. "<exact quote>" - <conflicting fact or missing evidence>
2. ...

Suggested draft
<the corrected text>

Next: <one action>
```

## Pitfalls

- Softening a correct claim. If the draft matches the facts, say `Send` and keep it.
- Inventing a fact to make the draft read better, like a delivery window nobody supplied.
- Treating an estimate as a promise, or the reverse. "Ships Friday" and "expected to dispatch Friday" are different claims.
- Rewriting the whole thing in your own voice. The user has to sign it.
- Saying you checked the layout, links or attachments. You only saw pasted text.

## Verify

- Every number and date in the suggested draft appears in the facts or the original.
- Each finding quotes the draft word for word.
- Eval cases: [evals/evals.json](evals/evals.json).
