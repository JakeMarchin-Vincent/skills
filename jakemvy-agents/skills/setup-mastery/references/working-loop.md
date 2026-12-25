# Working loop

```
idea -> questions -> spec -> small tickets -> build -> check -> yes -> live -> lesson
```

| Step | Done when |
|---|---|
| Questions | Every open decision has an answer |
| Spec | It says what done looks like and how to check it |
| Tickets | Each one can be shown working by itself |
| Build | Tests pass, on a branch, committed |
| Check | A fresh reviewer has compared the result with the spec |
| Yes | The owner has seen it and said yes to this change |
| Lesson | The fix went into a skill, a rule or a check |

Skip to Build for small fixes.

## Keeping chats sharp

- One chat, one job. Start a new one for a new job.
- After two failed corrections, start again with a better request. The failed attempts are in the way.
- Before a chat gets long, write down the decisions and the next step.
- Ask for evidence: the command output, the screenshot, the link.

## Helpers

Use one when the reading is wide and only the answer matters, or when a fresh pair of eyes should check the work. Give it the goal, the limits, the sources and the form of the answer. Use a cheaper model for lookups.

Offer helpers, don't require them. In a test Anthropic published, forcing delegation raised cost by about 55%.

Never have two helpers edit the same files. Check what comes back before repeating it.

## Unattended work

It needs a finish line, a check it can't edit, a spending or time limit, and somewhere to report. Run it once by hand first. If a source couldn't be read, it reports that. "Nothing new" is a different message.
