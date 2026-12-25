#!/usr/bin/env python3
"""Point this computer's Claude Code at one shared set of rules.

  install_rules.py --rules ~/my-setup/rules --computer laptop           show the change
  install_rules.py --rules ~/my-setup/rules --computer laptop --apply   back up and switch

The folder needs shared.md and <computer>.md. Blanks like [[your name]] must be filled in first.
"""
import argparse
import datetime
import pathlib
import re
import shutil
import sys

BLANK = re.compile(r"\[\[.+?\]\]")


def short(path, home):
    try:
        return "~/" + path.relative_to(home).as_posix()
    except ValueError:
        return path.as_posix()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rules", type=pathlib.Path, required=True, help="your copy of the rules folder")
    ap.add_argument("--computer", required=True, help="which computer file to use, such as laptop or server")
    ap.add_argument("--home", type=pathlib.Path, default=pathlib.Path.home())
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    home = a.home.expanduser().resolve()
    rules = a.rules.expanduser().resolve()
    files = [rules / "shared.md", rules / f"{a.computer}.md"]

    for f in files:
        if not f.is_file():
            print(f"Missing {f}")
            return 1
    blanks = [f"{f.name}:{n}: {b}" for f in files
              for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1) for b in BLANK.findall(line)]
    if blanks:
        print("Fill these in first:\n" + "\n".join(blanks))
        return 1

    target = home / ".claude" / "CLAUDE.md"
    new = "".join(f"@{short(f, home)}\n" for f in files)
    old = target.read_text(encoding="utf-8") if target.exists() else ""
    if old == new:
        print("Already on the shared rules.")
        return 0
    print(f"{target} ({len(old.splitlines())} lines) becomes:\n{new}")
    if old:
        print("Check that every old rule you want is in the shared files. The old file is backed up, but it stops loading.")
    if not a.apply:
        print("Nothing changed. Run again with --apply.")
        return 0
    if target.exists():
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        backup = target.with_name(f"CLAUDE.md.before-shared-{stamp}")
        shutil.copy2(target, backup)
        print(f"Saved the old rules as {backup.name}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(new, encoding="utf-8")
    print("Done. New chats use the shared rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
