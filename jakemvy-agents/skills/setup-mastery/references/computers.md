# More than one computer

```
        private git repo (master)
         rules · skills · guard
            |            |
         laptop       server  <- work happens here
            |            |
            +-- brain ---+
```

- **Pick a main computer.** Usually the server: it stays on, and chats survive a closed laptop. Connect with the desktop app's SSH option or Remote Control.
- **Same source, own details.** Both install the shared rules. Paths and "you're on the server" lines go in a short file on each computer.
- **Personal rules by import.** `~/.claude/CLAUDE.md` can be one line that imports the file from the cloned repo.
- **Sign-ins stay put.** Never copy keys or logins through the repo.
- **One writer per folder.** Two chats on one project use separate git worktrees.
- **Update on purpose.** Pull, run the audit, run one real job. Don't let changes land mid-task.

## New computer

1. Install Claude Code and sign in.
2. Clone the master repo.
3. Run `scripts/install_rules.py` to point `~/.claude/CLAUDE.md` at the shared rules, and link the core skills.
4. Install the guard and rehearse it.
5. Run `--compare` against the main computer.
6. Give a fresh chat one real job.

Cloud sessions don't see personal files. Anything they need has to be in the project's repo.
