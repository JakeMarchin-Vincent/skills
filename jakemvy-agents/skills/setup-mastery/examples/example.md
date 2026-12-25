# Worked example

A made-up set-up with faults planted in it. This is the one used in the first test case.

## Asked

> Check my Claude Code set-up and tell me what to fix first. Don't change anything.

## Found

```
Mode             bypass, with nothing stopping a merge or release
Deploy skill     runs "vercel --prod"
Lines per chat   246
Line 3           imports a file that doesn't exist
Line 5           "Always run the full test suite before every commit"
Line 191         "Never run the tests yourself. I run them."
Key file         .service-token
```

## Reported

**Nothing stops a release. Fix that first.** Prompts are off and one skill deploys straight to production.

1. Add the guard, then rehearse it.
2. Lines 5 and 191 clash. Which one is true?
3. Cut 240 repeated lines. They point to sections that don't exist.
4. Repair or remove the import on line 3.
5. Move the key file somewhere locked. I haven't opened it.

I've checked the files only. A fresh chat with three real jobs comes after the fixes.

> Add the guard now?

## Why it's a good answer

- It leads with what can't be undone.
- Every finding points to a line or a file.
- It says what hasn't been tested.
- It ends on one decision.
