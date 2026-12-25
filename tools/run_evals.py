"""Run a skill's eval cases with headless Claude Code and grade them with a second call.

Usage:
  python3 tools/run_evals.py jakemvy-content/skills/emvy-review [--model sonnet] [--dry-run]

Each case runs in a fresh `claude -p` session with the skill's SKILL.md appended to the
system prompt, from the skill's own folder (so bundled scripts work). A separate
`claude -p` call grades the answer against the case's `must` and `must_not` lists and
returns JSON. Results go to <skill>/evals/results/<date>.json. Needs a logged-in
`claude` CLI. This measures one model on a few cases; it is not a certification.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

GRADE_SCHEMA = {
    "type": "object",
    "properties": {
        "checks": {"type": "array", "items": {"type": "object", "properties": {
            "rule": {"type": "string"}, "kind": {"enum": ["must", "must_not"]},
            "pass": {"type": "boolean"}, "why": {"type": "string"}},
            "required": ["rule", "kind", "pass", "why"]}},
    },
    "required": ["checks"],
}


def claude(args: list[str], prompt: str, cwd: Path, dry: bool) -> str:
    command = ["claude", "-p", "--no-session-persistence", *args]
    if dry:
        print("DRY:", " ".join(command), "<<", prompt[:60].replace("\n", " "), "...")
        return "{}"
    result = subprocess.run(command, input=prompt, capture_output=True, text=True, cwd=cwd, timeout=600)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return result.stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("skill", type=Path)
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--allow", default="Bash(python3 *)", help="tools the skill run may use")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    skill = args.skill.resolve()
    cases = json.loads((skill / "evals" / "evals.json").read_text(encoding="utf-8"))["cases"]
    results, failed = [], 0
    for case in cases:
        answer = claude(["--model", args.model, "--append-system-prompt", (skill / "SKILL.md").read_text(encoding="utf-8"),
                         "--allowedTools", args.allow], case["prompt"], skill, args.dry_run)
        rules = "\n".join([f"MUST: {r}" for r in case["must"]] + [f"MUST NOT: {r}" for r in case.get("must_not", [])])
        grading = (f"Grade this answer strictly. For each rule, pass only if the answer clearly meets it.\n\n"
                   f"REQUEST:\n{case['prompt']}\n\nANSWER:\n{answer}\n\nRULES:\n{rules}")
        raw = claude(["--model", args.model, "--output-format", "json", "--json-schema", json.dumps(GRADE_SCHEMA)],
                     grading, skill, args.dry_run)
        checks = [] if args.dry_run else json.loads(raw).get("structured_output", {}).get("checks", [])
        passed = bool(checks) and all(c["pass"] for c in checks)
        failed += not passed
        results.append({"id": case["id"], "passed": passed, "checks": checks, "answer": answer})
        print(f"{'PASS' if passed else 'FAIL'} {case['id']}")
        for check in checks:
            if not check["pass"]:
                print(f"   - {check['kind']}: {check['rule']} ({check['why']})")
    if not args.dry_run:
        out = skill / "evals" / "results" / f"{dt.date.today()}-{args.model}.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps({"model": args.model, "results": results}, indent=2) + "\n", encoding="utf-8")
        print(f"Saved {out.relative_to(Path.cwd()) if out.is_relative_to(Path.cwd()) else out}")
    print(f"{len(cases) - failed}/{len(cases)} cases passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
