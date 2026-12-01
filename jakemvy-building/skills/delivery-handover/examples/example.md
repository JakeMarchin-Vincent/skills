# Example

Expected output for the `Run` prompt, written to the skill's output format. Hand-checked against the input. Not a recorded model run.

```text
Handover: booking site to Priya

| Deliverable | Evidence | Status |
| Online booking | flow test passed 28 Nov | Demonstrated |
| SMS reminders | sent in test, not checked on Priya's phone | Awaiting evidence |
| Admin calendar | demoed on the call; Priya: "looks good, I'll sign off once SMS works" | Demonstrated |

Open items
- SMS sender name not set: next set the sender name and send a test to Priya's phone, owner needed, due date to agree

Sign-off request (ready to paste)
Hi Priya,
Online booking and the admin calendar are working and ready for you to accept today. SMS reminders are still open: we need to set the sender name and send a test to your phone.
Support: help@studio.example
Can you reply to confirm you accept online booking and the admin calendar? We'll send the SMS test next.
```
