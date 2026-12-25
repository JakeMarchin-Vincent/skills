#!/usr/bin/env python3
"""Read-only check of a Claude Code set-up. Changes nothing and prints no secret values.

audit.py [--project DIR] [--json]      check this computer
audit.py --compare FILE                compare this computer with another audit's --json output
"""
import argparse
import hashlib
import json
import os
import pathlib
import re
import sys

HOME = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
LINES, MEMORY_LINES, MEMORY_BYTES, DESC, SKILL_LINES = 200, 200, 25_000, 1024, 500


def read(path):
    try:
        return path.read_text(errors="replace")
    except OSError:
        return ""


def load(path):
    try:
        return json.loads(read(path) or "{}")
    except json.JSONDecodeError:
        return None


def imports(path, depth=0):
    text = re.sub(r"```.*?```|`[^`\n]*`", "", read(path), flags=re.S)
    found = []
    for ref in re.findall(r"(?:^|\s)@([~./\w][^\s]*)", text):
        target = pathlib.Path(os.path.expanduser(ref))
        target = target if target.is_absolute() else path.parent / target
        if target.is_file():
            found.append(target)
            if depth < 4:
                found += imports(target, depth + 1)
        elif "/" in ref and ref.endswith(".md"):
            found.append(target)
    return found


def skill_list():
    out = {}
    for file in sorted((HOME / "skills").glob("*/SKILL.md")):
        text = read(file)
        head = text.split("---", 2)[1] if text.startswith("---") and text.count("---") > 1 else ""
        match = re.search(r"^description:[ \t]*(.*(?:\n[ \t]+.*)*)", head, re.M)
        desc = re.sub(r"\s+", " ", match.group(1)).strip(" >|-\"'") if match else ""
        out[file.parent.name] = {
            "hash": hashlib.sha256(text.encode()).hexdigest()[:12], "lines": len(text.splitlines()), "description": len(desc),
            "home": str(file.parent.resolve().parent).replace(str(pathlib.Path.home()), "~"),
            "manual": bool(re.search(r"^disable-model-invocation:\s*true", head, re.M))}
    return out


def audit(project):
    results = []

    def add(area, state, finding, fix=""):
        results.append({"area": area, "state": state, "finding": finding, "fix": fix})

    main = HOME / "CLAUDE.md"
    files = [main] + imports(main) if main.is_file() else []
    missing = [f.name for f in files if not f.is_file()]
    total = sum(len(read(f).splitlines()) for f in files)
    if not files:
        add("instructions", "fix", "No personal CLAUDE.md", "Write one with your standing rules")
    else:
        add("instructions", "ok" if total <= LINES else "fix", f"{total} lines load in every chat",
            "" if total <= LINES else f"Aim for under {LINES}: move procedures to skills")
    if missing:
        add("instructions", "fix", "Imports that don't exist: " + ", ".join(missing), "Repair or remove them")
    if project:
        claude, agents = project / "CLAUDE.md", project / "AGENTS.md"
        if claude.is_file() and agents.is_file():
            linked = agents.resolve() in [i.resolve() for i in imports(claude)] or claude.resolve() == agents.resolve()
            add("project", "ok" if linked else "fix", "CLAUDE.md " + ("shares" if linked else "does not import") + " AGENTS.md",
                "" if linked else "Put @AGENTS.md at the top of CLAUDE.md")
        elif not claude.is_file() and not agents.is_file():
            add("project", "fix", "No project instructions", "Add AGENTS.md with commands, checks and gotchas")
        else:
            add("project", "ok", "One project instructions file")

    settings = load(HOME / "settings.json")
    if settings is None:
        add("settings", "fix", "settings.json is not valid JSON", "Repair it")
        settings = {}
    perms, hooks = settings.get("permissions", {}), settings.get("hooks", {})
    pre = json.dumps(hooks.get("PreToolUse", []))
    guarded = "guard.py" in pre
    mode = perms.get("defaultMode", "default")
    if guarded:
        solid = '"onFailure": "block"' in pre
        add("safety", "ok" if solid else "fix", "Risky actions ask first" + ("" if solid else ", but a broken check lets them through"),
            "" if solid else 'Add "onFailure": "block"')
    elif perms.get("ask") or perms.get("deny"):
        add("safety", "ok", f"{len(perms.get('ask', []))} ask and {len(perms.get('deny', []))} deny rules")
    else:
        add("safety", "fix", f"Nothing stops a merge, release or mass delete (mode: {mode})", "Install scripts/guard.py")
    count = sum(len(group.get("hooks", [])) for groups in hooks.values() for group in groups)
    if count > 8:
        add("hooks", "look", f"{count} hooks run on events", "Remove any that belong to tools you stopped using")

    skills = skill_list()
    homes = sorted({s["home"] for s in skills.values()})
    if skills:
        listed = sum(s["description"] for s in skills.values() if not s["manual"])
        add("skills", "look" if len(skills) > 40 else "ok", f"{len(skills)} skills, about {listed:,} characters of descriptions",
            "Keep the core loaded and the rest on call" if len(skills) > 40 else "")
        if len(homes) > 2:
            add("skills", "fix", f"Skills load from {len(homes)} homes", "Pick one master and install from it")
        bad = [n for n, s in skills.items() if not s["description"] or s["description"] > DESC or s["lines"] > SKILL_LINES]
        if bad:
            add("skills", "fix", "Missing or oversized: " + ", ".join(bad[:8]), "Trim, or move detail to references/")

    for memory in sorted((HOME / "projects").glob("*/memory/MEMORY.md")):
        text = read(memory)
        if len(text.splitlines()) > MEMORY_LINES or len(text.encode()) > MEMORY_BYTES:
            add("memory", "fix", f"{memory.parent.parent.name}: index is too long to load fully", "Keep one line per memory")

    loose = [p.name for p in HOME.glob("*") if re.search(r"token|secret|api.?key", p.name, re.I) and p.is_file()]
    if loose:
        add("secrets", "look", f"{len(loose)} key files sit in the Claude folder", "Move them to a password manager or a locked env file")
    backups = [p for p in HOME.glob("*") if re.search(r"\.bak|\.save$", p.name)]
    if len(backups) > 3:
        add("tidy", "look", f"{len(backups)} old backup files", "Keep history in git")
    return {"results": results, "skills": skills, "mode": mode, "rules": hashlib.sha256(read(main).encode()).hexdigest()[:12]}


def compare(mine, theirs):
    a, b = mine["skills"], theirs["skills"]
    both = sorted(a.keys() & b.keys())
    return {"same_rules": mine["rules"] == theirs["rules"], "matching": [n for n in both if a[n]["hash"] == b[n]["hash"]],
            "different": [n for n in both if a[n]["hash"] != b[n]["hash"]],
            "only_here": sorted(a.keys() - b.keys()), "only_there": sorted(b.keys() - a.keys())}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", type=pathlib.Path)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--compare", type=pathlib.Path)
    args = ap.parse_args()
    report = audit(args.project)
    if args.compare:
        print(json.dumps(compare(report, json.loads(args.compare.read_text())), indent=1))
    elif args.json:
        print(json.dumps(report, indent=1))
    else:
        for r in report["results"]:
            print(f"{r['state'].upper():5} {r['area']:13} {r['finding']}" + (f"\n{'':20}-> {r['fix']}" if r["fix"] else ""))
        print(f"\n{sum(r['state'] == 'fix' for r in report['results'])} to fix")
    return 0


if __name__ == "__main__":
    sys.exit(main())
