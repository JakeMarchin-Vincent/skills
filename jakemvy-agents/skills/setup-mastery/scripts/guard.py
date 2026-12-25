#!/usr/bin/env python3
"""Ask a person before merging, releasing, force-pushing or mass deleting.

Claude Code PreToolUse hook. Reads the tool call on stdin. Prints an "ask"
decision for risky actions and nothing for everything else.
It catches honest mistakes. It is not a sandbox: a script can hide a command.
"""
import json
import os
import re
import shlex
import subprocess
import sys

MERGE, RELEASE, FORCE, DELETE = "merge", "release", "force-push", "mass delete"
MAIN = {"main", "master", "production"}
SHELLS = {"bash", "sh", "zsh", "dash", "ksh"}
WORDS = {"sudo", "command", "nohup", "time", "exec", "env", "nice", "do", "then", "else", "if", "while",
         "until", "!", "{", "npx", "bunx", "xargs", "flock", "ionice", "timeout"}
SSH_VALUE = set("BbcDEeFIiJLlmOoPpQRSWw")
SAFE_DIRS = {"node_modules", ".next", "dist", "build", "coverage", ".turbo", ".cache", "__pycache__",
             ".venv", "venv", ".pytest_cache", "test-results", "playwright-report", "out", "target"}
REHEARSE = {"build", "preview", "check", "--dry-run"}
SAFE_ROOTS = ("/tmp/", "/private/tmp/", "/var/folders/", "/private/var/folders/")
RAW = [
    (MERGE, r"\bgh\s+pr\s+merge\b|mergePullRequest|enablePullRequestAutoMerge|/pulls/\d+/merge\b"),
    (FORCE, r"\bgit\b[^\n;|&]*\bpush\b[^\n;|&]*(\s--force|\s-f\b|\s\+\w)"),
    (RELEASE, r"\bvercel\b[^\n;|&]*(--prod\b|\spromote\b|\srollback\b)|\brelease\.sh\b|\b(npm|pnpm|yarn)\s+publish\b|\bgh\s+release\s+create\b"),
    (DELETE, r"\brm\s+(-\w+\s+)*-\w*[rR]|\bgh\s+repo\s+delete\b"),
]
MCP = [
    (MERGE, r"merge_pull_request$|set_auto_merge$|enable_auto_merge$"),
    (RELEASE, r"request_promote$|request_rollback$|approve_rolling_release_stage$|complete_rolling_release$"),
    (DELETE, r"delete_repository$|delete_project$"),
]


def tokenise(text):
    lex = shlex.shlex(text, posix=True, punctuation_chars=";&|()\n")
    lex.whitespace, lex.whitespace_split, lex.commenters = " \t\r", True, ""
    out, cur = [], []
    for tok in lex:
        if tok and set(tok) <= set(";&|()\n"):
            out.append(cur)
            cur = []
        else:
            cur.append(tok)
    return [seg for seg in out + [cur] if seg]


def unwrap(seg):
    """Drop VAR=x, sudo, timeout 60 and similar so the real command comes first."""
    seg = list(seg)
    while seg:
        head = os.path.basename(seg[0])
        if re.match(r"^\w+=", seg[0]):
            seg.pop(0)
        elif head in WORDS:
            seg.pop(0)
            while seg and (seg[0].startswith("-") or (head in {"timeout", "nice", "ionice"} and re.match(r"^\d+[smh]?$", seg[0]))
                           or (head == "flock" and seg[0].startswith("/"))):
                seg.pop(0)
        elif head in {"pnpm", "yarn", "npm"} and len(seg) > 1 and seg[1] in {"dlx", "exec"}:
            seg = [s for s in seg[2:] if s != "--"]
        else:
            break
    return seg


def positional(args, value_flags=()):
    out, skip = [], False
    for a in args:
        if skip:
            skip = False
        elif a in value_flags:
            skip = True
        elif not a.startswith("-"):
            out.append(a)
    return out


def split_heredocs(text):
    """Take out heredoc bodies. Keep only the ones a shell will run."""
    out, runs, lines, i = [], [], text.split("\n"), 0
    while i < len(lines):
        out.append(lines[i])
        tags = re.findall(r"<<-?\s*[\"'\\]?(\w+)", lines[i])
        opener = lines[i]
        i += 1
        for tag in tags:
            end = next((j for j in range(i, len(lines)) if lines[j].strip() == tag), None)
            if end is None:
                break
            if re.search(r"\b(ssh|bash|sh|zsh)\b", opener) and not re.search(r"\b(python3?|node|cat|tee|psql|sqlite3)\b", opener):
                runs.append("\n".join(lines[i:end]))
            i = end + 1
    return "\n".join(out), runs


def expand(target, whole):
    """Fill in variables that were set to plain text earlier in the same command."""
    for _ in range(3):
        var = re.search(r"\$\{?(\w+)\}?", target)
        found = var and re.findall(r"(?:^|[\s;&])%s=[\"']?([^\s;&\"'$`]+)" % var.group(1), whole)
        if not found or len(set(found)) != 1:
            break
        target = target.replace(var.group(0), found[0], 1)
    return target


def in_temp(cwd, whole):
    """True when every cd in the command, or the folder it starts in, is a temp folder."""
    moves = [expand(m, whole) for m in re.findall(r"(?:^|[\s;&(])cd\s+[\"']?([^\s;&\"')]+)", whole)]
    absolute = [m for m in moves if m.startswith(("/", "~", "$"))]
    places = absolute or [cwd or ""]
    return all((p + "/").startswith(SAFE_ROOTS) for p in places) and not any(".." in m for m in moves)


def safe_to_delete(target, whole, cwd=""):
    target = expand(target, whole)
    var = re.match(r"^\$\{?(\w+)\}?(/.*)?$", target)
    if var:
        return bool(re.search(r"\b%s=[\"']?\$\(mktemp" % var.group(1), whole)) and ".." not in target
    if ".." in target.split("/"):
        return False
    clean = target.rstrip("/")
    if not clean.startswith(("/", "~", "$")) and in_temp(cwd, whole):
        return True
    return clean.startswith(SAFE_ROOTS) or os.path.basename(clean) in SAFE_DIRS


def on_main(cwd):
    try:
        got = subprocess.run(["git", "-C", cwd or ".", "branch", "--show-current"],
                             capture_output=True, text=True, timeout=3)
        return got.stdout.strip() in MAIN
    except (OSError, subprocess.SubprocessError):
        return False


def check_git(args, cwd):
    where = cwd
    while args and args[0].startswith("-"):
        if args[0] in {"-C", "-c", "--git-dir", "--work-tree"}:
            if args[0] == "-C" and len(args) > 1 and cwd is not None:
                where = os.path.join(cwd or ".", os.path.expanduser(args[1]))
            args = args[2:]
        else:
            args = args[1:]
    if not args or "--dry-run" in args:
        return None
    if args[0] == "clean" and any(re.match(r"^-\w*f", a) or a == "--force" for a in args):
        return DELETE
    if args[0] != "push":
        return None
    rest = args[1:]
    if any(a.startswith("--force") or a == "--mirror" or re.match(r"^-[a-zA-Z]*f", a) for a in rest):
        return FORCE
    refs = positional(rest, {"-o", "--push-option", "--repo"})[1:]
    if any(r.startswith("+") for r in refs):
        return FORCE
    if any(r.split(":")[-1].replace("refs/heads/", "") in MAIN for r in refs):
        return RELEASE
    if where is not None and (not refs or "HEAD" in refs) and on_main(where):
        return RELEASE
    return None


def check_gh(args):
    words = positional(args, {"-R", "--repo", "--hostname"})
    if words[:2] == ["pr", "merge"]:
        return MERGE
    if words[:2] == ["repo", "delete"]:
        return DELETE
    if words[:2] == ["release", "create"]:
        return RELEASE
    text = " ".join(args)
    if words[:2] == ["repo", "edit"] and re.search(r"--visibility[ =]public", text):
        return RELEASE
    if words[:1] == ["api"]:
        if re.search(r"mergePullRequest|enablePullRequestAutoMerge", text):
            return MERGE
        writes = re.search(r"(-X|--method)[ =]?(PUT|POST)", text, re.I)
        if writes and re.search(r"/pulls/[^/ ]+/merge\b|/merges\b", text):
            return MERGE
        if re.search(r"(-X|--method)[ =]?DELETE", text, re.I) and re.search(r"(^| )/?repos/[^/ ]+/[^/ ]+( |$)", text):
            return DELETE
    return None


def check_segment(seg, whole, cwd, depth):
    seg = unwrap(seg)
    if not seg:
        return None
    head, args = os.path.basename(seg[0]), seg[1:]
    if head == "ssh":
        i = 0
        while i < len(args) and args[i].startswith("-"):
            i += 2 if len(args[i]) == 2 and args[i][1] in SSH_VALUE else 1
        return check_command(" ".join(args[i + 1:]), None, depth + 1)
    if head == "eval":
        return check_command(" ".join(args), cwd, depth + 1)
    if head in SHELLS:
        for i, a in enumerate(args):
            if re.match(r"^-\w*c\w*$", a) and i + 1 < len(args):
                return check_command(args[i + 1], cwd, depth + 1)
        if args and os.path.basename(args[0]) == "release.sh":
            return None if args[1:2] and args[1] in REHEARSE else RELEASE
        return None
    if "--help" in args:
        return None
    if head == "release.sh":
        return None if args and args[0] in REHEARSE else RELEASE
    if head == "git":
        return check_git(args, cwd)
    if head == "gh":
        return check_gh(args)
    if head == "vercel":
        words = positional(args, {"--token", "--scope", "-S", "--cwd"})
        ships = words[:1] in ([], ["deploy"]) and ("--prod" in args or "--target=production" in args)
        if ships or words[:1] in (["promote"], ["rollback"]):
            return RELEASE
        return DELETE if words[:1] in (["remove"], ["rm"]) else None
    if head in {"npm", "pnpm", "yarn"} and args[:1] == ["publish"] and "--dry-run" not in args:
        return RELEASE
    if head == "rm":
        flags = [a for a in args if a.startswith("-")]
        if any(a == "--recursive" or re.match(r"^-[a-zA-Z]*[rR]", a) for a in flags):
            targets = [a for a in args if not a.startswith("-")]
            if not all(safe_to_delete(t, whole, cwd) for t in targets):
                return DELETE
    if head == "find" and args and ("-delete" in args or re.search(r"-exec(dir)? (\S*/)?rm ", " ".join(args))):
        if not (args[0] + "/").startswith(SAFE_ROOTS):
            return DELETE
    if head == "rsync" and any(a.startswith("--delete") for a in args) and "--dry-run" not in args:
        return DELETE
    return None


def check_command(text, cwd="", depth=0):
    """Return the kind of risky action in a shell command, or None."""
    if depth > 6:
        return next((kind for kind, rx in RAW if re.search(rx, text)), None)
    text, scripts = split_heredocs(text)
    for script in scripts:
        kind = check_command(script, None, depth + 1)
        if kind:
            return kind
    try:
        segments = tokenise(text)
    except ValueError:  # unbalanced quotes, often a heredoc: fall back to plain matching
        return next((kind for kind, rx in RAW if re.search(rx, text)), None)
    for seg in segments:
        kind = check_segment(seg, text, cwd, depth)
        if kind:
            return kind
    for inner in re.findall(r"\$\(([^()]*)\)|`([^`]*)`", text):
        kind = check_command(inner[0] or inner[1], cwd, depth + 1)
        if kind:
            return kind
    return None


def check_call(call):
    name, data = call.get("tool_name", ""), call.get("tool_input") or {}
    if name in {"Bash", "Monitor"} or name.endswith("run_in_terminal"):
        return check_command(str(data.get("command", "")), call.get("cwd") or "")
    if not name.startswith("mcp__"):
        return None
    if name.endswith("set_auto_merge") and data.get("enabled") is False:
        return None
    for kind, rx in MCP:
        if re.search(rx, name):
            return kind
    if re.search(r"(create_or_update_file|push_files|delete_file)$", name) and data.get("branch") in MAIN:
        return RELEASE
    if name.endswith("create_deployment") and "production" in json.dumps(data):
        return RELEASE
    return None


def main():
    kind = check_call(json.load(sys.stdin))
    if kind:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": f"This looks like a {kind}. It needs a yes for this exact action. "
                                        "If nobody can answer, stop and report it. Do not try another route."}}))


if __name__ == "__main__":
    main()
