"""Catalogue linter: skill frontmatter, layout, evals and marketplace. No dependencies."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "tools" / "lint-config.json").read_text(encoding="utf-8"))
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")


def tracked() -> list[str]:
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                         capture_output=True, check=True).stdout
    return sorted({p for p in out.decode().split("\0") if p and (ROOT / p).exists()})


def frontmatter(text: str) -> tuple[dict, str] | None:
    """Parse the small YAML subset skills use: top-level scalars plus one nested level."""
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        return None
    head, body = text[4:].split("\n---\n", 1)
    data: dict = {}
    parent = None
    for line in head.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        key, _, value = line.strip().partition(":")
        value = value.strip().strip('"').strip("'")
        if indent == 0:
            data[key] = value if value else {}
            parent = key if not value else None
        elif indent == 2 and parent and isinstance(data[parent], dict):
            data[parent][key] = value
    return data, body


def check_skill(path: str, files: set[str], errors: list[str]) -> str | None:
    skill_dir = Path(path).parent
    text = (ROOT / path).read_text(encoding="utf-8")
    parsed = frontmatter(text)
    if parsed is None:
        errors.append(f"{path}: missing --- frontmatter block")
        return None
    meta, body = parsed
    name = str(meta.get("name", ""))
    desc = str(meta.get("description", ""))
    is_template = skill_dir.as_posix() == "_template"
    if not NAME_RE.match(name):
        errors.append(f"{path}: name '{name}' must be lowercase letters, digits and single hyphens")
    if len(name) > CONFIG["max_name"]:
        errors.append(f"{path}: name is {len(name)} chars (max {CONFIG['max_name']})")
    if not is_template and name != skill_dir.name:
        errors.append(f"{path}: name '{name}' must match its folder '{skill_dir.name}'")
    if not desc:
        errors.append(f"{path}: description is empty")
    elif len(desc) > CONFIG["max_description"]:
        message = f"{path}: description is {len(desc)} chars (max {CONFIG['max_description']})"
        if name in CONFIG["legacy_skills"]:
            print(f"WARN: {message} (legacy, fix at next version)", file=sys.stderr)
        else:
            errors.append(message)
    md = meta.get("metadata") if isinstance(meta.get("metadata"), dict) else {}
    if md.get("author") != CONFIG["author"]:
        errors.append(f"{path}: metadata.author must be \"{CONFIG['author']}\"")
    if md.get("org") != CONFIG["org"]:
        errors.append(f"{path}: metadata.org must be \"{CONFIG['org']}\"")
    if not is_template and str(md.get("internal", "")).split("#")[0].strip() in ("true", "1"):
        errors.append(f"{path}: metadata.internal hides the skill from installers; remove it")
    if not body.strip():
        errors.append(f"{path}: body is empty")

    legacy = name in CONFIG["legacy_skills"]
    if not legacy:
        headings = [h.strip().lower() for h in re.findall(r"(?m)^##\s+(.+)$", body)]
        for section in CONFIG["required_sections"]:
            if not any(h.startswith(section.lower()) for h in headings):
                errors.append(f"{path}: missing '## {section}...' section")
        for rel in CONFIG["required_files"]:
            if (skill_dir / rel).as_posix() not in files:
                errors.append(f"{path}: missing {skill_dir / rel}")
        if not any(f.startswith((skill_dir / "examples").as_posix() + "/") for f in files):
            errors.append(f"{path}: examples/ needs at least one file")
        evals = ROOT / skill_dir / "evals" / "evals.json"
        if evals.is_file():
            try:
                cases = json.loads(evals.read_text(encoding="utf-8")).get("cases", [])
            except json.JSONDecodeError as exc:
                errors.append(f"{evals.relative_to(ROOT)}: invalid JSON ({exc})")
                cases = []
            if len(cases) < CONFIG["min_eval_cases"]:
                errors.append(f"{evals.relative_to(ROOT)}: {len(cases)} cases (min {CONFIG['min_eval_cases']})")
            for i, case in enumerate(cases):
                if not all(case.get(k) for k in ("id", "prompt", "must")):
                    errors.append(f"{evals.relative_to(ROOT)}: case {i} needs id, prompt and must")

    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        resolved = (ROOT / skill_dir / target.split("#")[0]).resolve()
        if not resolved.is_relative_to((ROOT / skill_dir).resolve()):
            errors.append(f"{path}: link '{target}' leaves the skill folder")
        elif not resolved.exists():
            errors.append(f"{path}: link '{target}' does not resolve")
    return None if is_template else name


def check_marketplace(errors: list[str]) -> set[str]:
    prefix = CONFIG["category_prefix"]
    market_path = ROOT / ".claude-plugin" / "marketplace.json"
    try:
        market = json.loads(market_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f".claude-plugin/marketplace.json: {exc}")
        return set()
    entries = {p.get("name"): p for p in market.get("plugins", [])}
    folders = {p.name for p in ROOT.iterdir() if p.is_dir() and p.name.startswith(prefix)}
    for missing in sorted(folders - set(entries)):
        errors.append(f"{missing}/: folder is not listed in marketplace.json")
    skills = {p.parent.name: f"./{p.parent.relative_to(ROOT).as_posix()}" for p in ROOT.glob(f"{prefix}*/skills/*/SKILL.md")}
    for missing in sorted(set(skills) - set(entries)):
        errors.append(f"marketplace.json: skill '{missing}' has no entry, so it can't be installed by itself")
    for name, entry in sorted(entries.items()):
        if name in skills:
            if entry.get("source") != skills[name]:
                errors.append(f"marketplace.json: skill '{name}' source must be '{skills[name]}'")
            continue
        if not str(name).startswith(prefix):
            errors.append(f"marketplace.json: plugin '{name}' must start with '{prefix}'")
        if entry.get("source") != f"./{name}":
            errors.append(f"marketplace.json: plugin '{name}' source must be './{name}'")
        if name not in folders:
            errors.append(f"marketplace.json: plugin '{name}' has no folder")
            continue
        manifest = ROOT / name / ".claude-plugin" / "plugin.json"
        if not manifest.is_file():
            errors.append(f"{name}/.claude-plugin/plugin.json is missing")
        elif json.loads(manifest.read_text(encoding="utf-8")).get("name") != name:
            errors.append(f"{name}/.claude-plugin/plugin.json name must be '{name}'")
    return folders


def main() -> int:
    errors: list[str] = []
    files = set(tracked())
    categories = check_marketplace(errors)
    seen: dict[str, str] = {}
    for path in sorted(f for f in files if f.endswith("SKILL.md")):
        parts = Path(path).parts
        in_category = len(parts) == 4 and parts[0] in categories and parts[1] == "skills"
        if not (in_category or path == "_template/SKILL.md"):
            errors.append(f"{path}: skills live at jakemvy-<category>/skills/<name>/SKILL.md")
        name = check_skill(path, files, errors)
        if name:
            if name in seen:
                # Hermes resolves owner/repo/<name> by searching the tree, so names must be unique.
                errors.append(f"{path}: name '{name}' already used by {seen[name]}")
            seen[name] = path
    for error in errors:
        print(f"FAIL: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"Lint passed: {len(seen)} skills, {len(categories)} categories, template OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
