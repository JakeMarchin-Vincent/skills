#!/usr/bin/env python3
"""Add or remove the guard hook in Claude Code's personal settings. Shows the change unless --apply is given."""
import argparse
import json
import os
import pathlib
import shutil
import sys
import time

HOME = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
SOURCE = pathlib.Path(__file__).with_name("guard.py")
TARGET = HOME / "guard" / "guard.py"


def without_guard(groups):
    kept = []
    for group in groups:
        hooks = [h for h in group.get("hooks", []) if str(TARGET) not in h.get("command", "")]
        if hooks:
            kept.append({**group, "hooks": hooks})
    return kept


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--remove", action="store_true")
    args = ap.parse_args()
    file = HOME / "settings.json"
    try:
        settings = json.loads(file.read_text()) if file.exists() else {}
    except json.JSONDecodeError as error:
        sys.exit(f"settings.json is not valid JSON ({error}). Nothing changed.")
    hooks = settings.setdefault("hooks", {})
    groups = without_guard(hooks.get("PreToolUse", []))
    if not args.remove:
        groups.append({"matcher": "^(Bash|Monitor|mcp__.*)$", "hooks": [
            {"type": "command", "command": f'python3 "{TARGET}"', "timeout": 10, "onFailure": "block"}]})
    if groups:
        hooks["PreToolUse"] = groups
    else:
        hooks.pop("PreToolUse", None)
    if not hooks:
        settings.pop("hooks")
    print(("Remove the guard from " if args.remove else "Add the guard to ") + str(file))
    if not args.apply:
        print("Nothing changed. Run again with --apply.")
        return
    HOME.mkdir(parents=True, exist_ok=True)
    if file.exists():
        backup = file.with_name(f"settings.json.before-guard-{time.strftime('%Y%m%d-%H%M%S')}")
        shutil.copy2(file, backup)
        print(f"Saved the old settings as {backup.name}")
    if not args.remove:
        TARGET.parent.mkdir(exist_ok=True)
        shutil.copy2(SOURCE, TARGET)
    temp = file.with_suffix(".tmp")
    temp.write_text(json.dumps(settings, indent=2) + "\n")
    if file.exists():
        shutil.copymode(file, temp)
    os.replace(temp, file)
    print("Done. Start a fresh chat and rehearse it.")


if __name__ == "__main__":
    main()
