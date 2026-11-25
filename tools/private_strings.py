"""Block private strings in tracked files: IPs, real emails, home paths, private names.

Private names come from config/private-strings.txt (git-ignored) and the
PRIVATE_STRINGS env var (one per line; a CI secret). Matches are reported by
file and line with the value masked, so CI logs never repeat the secret.
"""
from __future__ import annotations

import ipaddress
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "tools" / "lint-config.json").read_text(encoding="utf-8"))
NAMES_FILE = ROOT / "config" / "private-strings.txt"

IPV4 = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d{1,3}){3})(?![\w.])")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})\b")
HOME = re.compile(r"(?:/home/|/Users/)(?!<|\$|\{|you\b|your|name\b|user\b|me\b|runner\b)[A-Za-z0-9._-]+")
TAILNET = re.compile(r"\b[\w-]+\.ts\.net\b")
DOC_NETS = [ipaddress.ip_network(n) for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")]


def private_names() -> list[str]:
    raw = os.environ.get("PRIVATE_STRINGS", "")
    if NAMES_FILE.is_file():
        raw += "\n" + NAMES_FILE.read_text(encoding="utf-8")
    names = {line.strip() for line in raw.splitlines()}
    return sorted(n for n in names if n and not n.startswith("#"))


def ip_is_private_leak(value: str) -> bool:
    try:
        ip = ipaddress.ip_address(value)
    except ValueError:
        return False  # not an IP, e.g. a version string like 1.2.300.4
    if value in CONFIG["allowed_ips"] or any(ip in net for net in DOC_NETS):
        return False
    return True


def email_is_leak(domain: str) -> bool:
    domain = domain.lower()
    return not any(domain == d or domain.endswith("." + d) for d in CONFIG["allowed_email_domains"]) \
        and not domain.endswith((".example", ".invalid", ".test"))


def scan(files: list[str], names: list[str]) -> list[str]:
    name_res = [(i, re.compile(rf"(?i)(?<![\w]){re.escape(n)}(?![\w])")) for i, n in enumerate(names, 1)]
    hits = []
    for rel in files:
        path = ROOT / rel
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binary; gitleaks covers secrets in those
        for lineno, line in enumerate(text.splitlines(), 1):
            where = f"{rel}:{lineno}"
            if any(ip_is_private_leak(m.group(1)) for m in IPV4.finditer(line)):
                hits.append(f"{where}: IP address")
            if any(email_is_leak(m.group(1)) for m in EMAIL.finditer(line)):
                hits.append(f"{where}: email address")
            if HOME.search(line):
                hits.append(f"{where}: home directory path")
            if TAILNET.search(line):
                hits.append(f"{where}: tailnet hostname")
            for i, rx in name_res:
                if rx.search(line):
                    hits.append(f"{where}: private name #{i}")
    return hits


def main() -> int:
    listing = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                             capture_output=True, check=True).stdout.decode()
    files = sorted(f for f in listing.split("\0") if f and (ROOT / f).is_file())
    names = private_names()
    if not names:
        print("WARN: no private names loaded (set PRIVATE_STRINGS or config/private-strings.txt).", file=sys.stderr)
    hits = scan(files, names)
    for hit in hits:
        print(f"FAIL: {hit}", file=sys.stderr)
    if hits:
        return 1
    print(f"Private-string gate passed: {len(files)} files, {len(names)} private names.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
