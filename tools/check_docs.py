"""Offline Markdown check for a stationary checkout. Never follows symlinks."""
import argparse
import os
import re
from pathlib import Path
from urllib.parse import unquote

# Common single-line Markdown links, images and reference definitions.
LINK = re.compile(r'(?:\]\(\s*|^ {0,3}\[[^\]]+\]:\s*)(?:<([^>]+)>|((?:[^\s()]|\([^()]*\))+))')
FENCE = re.compile(r' {0,3}(`{3,}|~{3,})')


def inventory(root):
    # Only inventory real entries. Never pass a Markdown path to the OS.
    paths, docs, pending = {Path('.')}, [], [Path('.')]
    while pending:
        folder = pending.pop()
        with os.scandir(root / folder) as entries:
            for entry in entries:
                if entry.name == '.git' or entry.is_symlink():
                    continue
                path = folder / entry.name
                if entry.is_dir(follow_symlinks=False):
                    pending.append(path)
                elif entry.is_file(follow_symlinks=False):
                    if path.suffix.lower() in {'.md', '.markdown', '.mdx'}:
                        docs.append(path)
                else:
                    continue
                paths.add(path)
    return paths, sorted(docs)


def problem(dest, folder, paths):
    if re.match(r'(?i)^(?:[a-z][a-z0-9+.-]*:|//)', dest):
        return None
    path = unquote(re.split(r'[?#]', dest, maxsplit=1)[0])
    if not path:
        return None
    target = Path('.') if path.startswith('/') else folder
    for part in path.split('/'):
        if part == '..':
            if target == Path('.'):
                return 'outside root'
            target = target.parent
        elif part not in ('', '.'):
            target /= part
    if target not in paths:
        return 'broken or excluded'
    return None


PAIR = r'[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+'
REFERENCE = re.compile(
    r'(?<![\w.-])(?:(?:www\.)?github\.com[/:]|raw\.githubusercontent\.com/|(?<![/@]))'
    r'(' + PAIR + r')', re.I)


def load_retired(file):
    names = set()
    if file:
        for number, line in enumerate(file.read_text(encoding='utf-8-sig').splitlines(), 1):
            name = line.strip().lower()
            if not name or name.startswith('#'):
                continue
            if not re.fullmatch(PAIR, name):
                raise ValueError(f'{file}:{number}: expected owner/repo')
            names.add(name)
    return names


def findings(root, doc, paths, retired):
    fence = None
    with (root / doc).open(encoding='utf-8-sig') as source:
        for number, line in enumerate(source, 1):
            # Retired names matter even in sample clone commands.
            if retired:
                for ref in REFERENCE.finditer(line):
                    name = ref[1].lower().rstrip('.')
                    if name not in retired and name.endswith('.git'):
                        name = name[:-4]
                    if name in retired:
                        yield f'{doc}:{number}: retired: {name}'
            if fence:
                if re.fullmatch(r' {0,3}' + fence[0] + '{%d,}' % len(fence) + r'\s*', line):
                    fence = None
                continue
            marker = FENCE.match(line)
            if marker:
                fence = marker[1]
                continue
            for match in LINK.finditer(re.sub(r'(`+).*?\1', ' ', line)):
                dest = match[1] or match[2]
                issue = problem(dest, doc.parent, paths)
                if issue:
                    yield f'{doc}:{number}: {issue}: {dest!r}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ROOT', type=Path)
    parser.add_argument('--retired', type=Path, metavar='FILE', help='one owner/repo per line')
    args = parser.parse_args()
    count = 0
    try:
        retired = load_retired(args.retired)
        paths, docs = inventory(args.ROOT)
        for doc in docs:
            for message in findings(args.ROOT, doc, paths, retired):
                print(message)
                count += 1
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f'{len(docs)} Markdown files; {count} findings')
    return int(bool(count))


if __name__ == '__main__':
    raise SystemExit(main())