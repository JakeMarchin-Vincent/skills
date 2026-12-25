---
name: delivery-handover
description: Use when handing finished client work to its owner.
license: MIT
metadata:
  version: "1.1.0"
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Prepare a client handover

Turn delivery notes into a short handover: what was promised, the evidence for each item, what's still open and who owns it. End with a sign-off request the owner can reply to. Drafts in the conversation only; nothing is sent.

## When to use

- A team is handing finished or partly finished work to the person who will own it.
- The user has the agreed deliverables plus test notes, open tasks or support details.
- Not for writing the contract or setting service levels.

## Prereqs

- The agreed deliverables, from a quote, scope or ticket list.
- Evidence: test results, demo notes, screenshots described, owner comments.
- Open work and support details, if any.
- If there are no deliverables at all, ask for them. Otherwise start with what you have.

## Run

> Hand over the booking site to Priya. Agreed: online booking, SMS reminders, admin calendar. Tests: booking flow passed on 28 Nov; SMS sent in test but not checked on Priya's phone; admin calendar demoed on the call, Priya said "looks good, I'll sign off once SMS works". Open: SMS sender name not set. Support: email help@studio.example.

## Procedure

1. **List each deliverable** exactly as agreed. **Done:** nothing added, nothing dropped.
2. **Give each a status** with its evidence:
   - `Demonstrated`: a test or demo shows it working.
   - `Failed`: a test shows it not working.
   - `Awaiting evidence`: no test or demo yet.
   - `Accepted`: only when the notes contain the owner's own sign-off.
   A passing test demonstrates behaviour. It is not acceptance. **Done:** every item has one status and the evidence behind it.
3. **Assign open items.** Each gets a next action and a person. If no one is named, write `owner needed`. If no date, write `date to agree`. **Done:** no open item without a next step.
4. **Draft the sign-off request.** Separate what the owner can accept today from what is still open. Include support contact and operating notes if supplied. **Done:** the owner can reply "yes" to a specific list.

## Output

```text
Handover: <project> to <owner>

| Deliverable | Evidence | Status |

Open items
- <item>: next <action>, owner <person or "owner needed">, due <date or "date to agree">

Sign-off request (ready to paste)
Hi <owner>,
<Items ready to accept today.> <Items still open and what happens next.>
Support: <contact, if supplied>
Can you reply to confirm you accept <items>?
```

## Pitfalls

- Marking something accepted because a test passed. Acceptance comes from the owner.
- Treating a conditional comment as sign-off. "I'll sign off once SMS works" is not acceptance.
- Inventing service levels, warranty terms, access rights or completion dates.
- Asking the owner to accept open items along with finished ones.
- Sending the request. Draft it; the user sends it.

## Verify

- Every status cites evidence from the notes.
- Nothing is `Accepted` without the owner's own words.
- Eval cases: [evals/evals.json](evals/evals.json).
