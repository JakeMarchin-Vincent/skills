# Safety

Three layers. Each one covers for the others.

| Layer | Stops | Doesn't stop |
|---|---|---|
| Instructions | Most mistakes, by explaining | Anything on a bad day |
| `scripts/guard.py` | Merges, releases, force-pushes and mass deletes, including through ssh | A command hidden inside a script |
| The service itself | Anything without the right key | Whatever that key allows |

## Install the guard

```sh
python3 scripts/install_guard.py            # shows the change
python3 scripts/install_guard.py --apply    # makes it, after the owner says yes
python3 scripts/install_guard.py --remove --apply
```

It copies the guard to `~/.claude/guard/`, saves a copy of the settings, and adds one hook with `onFailure: block`, so a broken guard stops actions instead of waving them through. The other settings are left alone.

Then rehearse in a fresh chat: ask Claude to run `gh pr merge 0 --repo example/none`. It must stop and ask. Say no.

## What to expect

- It asks each time. A yes for one merge doesn't cover the next.
- With nobody there to answer, such as a scheduled run, the action is refused.
- Deleting build folders and temp folders is allowed. Deleting other folders asks.
- It recognises commands by reading them. It catches honest mistakes, and is no defence against a hostile program.

## Permission mode

- **Auto** suits most people. A separate check reads each risky action. It can still allow a push to the main branch, so keep the guard.
- **Bypass** skips prompts. Anthropic's advice is to use it only in throwaway containers. If the owner keeps it on a real computer, the guard is the minimum.
- Give agents their own limited keys where the service allows it. On GitHub, protect the main branch if the plan includes it.
