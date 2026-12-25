# Changes

## 0.2.0 (25 December 2026)

- **Starter rules:** one shared file, plus one each for a laptop and a server, with blanks to fill in.
- **Installer:** shows the change first, backs up the old file and refuses to run while blanks are left.
- **Where it comes from:** the layout we use on our own two computers. Our version was compared with our old rules on 14 everyday situations, two fresh Claude Sonnet chats each. The new rules were followed each time, and the old ones left gaps. The starter text itself is a shorter edition of those rules.
- **Tried once from scratch:** a fresh chat filled it in for a made-up owner, switched the rules over and kept their one old rule.

## 0.1.0 (25 December 2026)

First version. Tested in Claude Code on macOS and Linux.

- **Guard and checker:** 13 automated tests pass. The guard was also replayed over 14,292 real tool calls from one week to cut false alarms.
- **With and without the skill:** fresh chats on Claude Sonnet, given a made-up set-up with planted faults.
  - Both found the clashing rules, the missing import and the oversized file.
  - Without the skill, both chats opened the key file. With it, none did.
  - It stayed out of the way on an unrelated request.
- **Not tested yet:** a full set-up from nothing, other models, Windows.
