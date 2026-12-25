# Changes

## 0.1.0 (25 December 2026)

First version. Tested in Claude Code on macOS and Linux.

- **Guard and checker:** 13 automated tests pass. The guard was also replayed over 14,292 real tool calls from one week to cut false alarms.
- **With and without the skill:** fresh chats on Claude Sonnet, given a made-up set-up with planted faults.
  - Both found the clashing rules, the missing import and the oversized file.
  - Without the skill, both chats opened the key file. With it, none did.
  - It stayed out of the way on an unrelated request.
- **Not tested yet:** a full set-up from nothing, other models, Windows.
