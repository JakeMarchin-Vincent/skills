"""Summarise SEO fields in saved HTML using the Python standard library."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {"title": [], "h1": [], "description": []}
        self.active = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("title", "h1"):
            self.active = tag
            self.fields[tag].append("")
        if tag == "meta" and (attrs.get("name") or "").lower() == "description":
            self.fields["description"].append(attrs.get("content") or "")

    def handle_endtag(self, tag):
        if tag == self.active:
            self.active = None

    def handle_data(self, text):
        if self.active:
            self.fields[self.active][-1] += text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--sample", action="store_true")
    group.add_argument("directory", nargs="?", type=Path)
    args = parser.parse_args()
    folder = Path(__file__).with_name("sample") if args.sample else args.directory
    if not folder.is_dir():
        parser.error("Expected a directory containing saved HTML")
    results = {}
    for path in sorted(folder.rglob("*")):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() not in (".htm", ".html"):
            continue
        page = Page()
        page.feed(path.read_text(encoding="utf-8-sig", errors="replace"))
        page.close()
        results[str(path.relative_to(folder))] = {
            key: [" ".join(value.split()) for value in values]
            for key, values in page.fields.items()
        }
    if not results:
        parser.error("No HTML pages found")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
