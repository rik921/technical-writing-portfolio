"""Check generated portfolio navigation, assets, and fragment targets."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

SITE = "https://rik921.github.io"
BASE = "/technical-writing-portfolio/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.anchors = set()
        self.duplicates = set()
        self.links = []
        self.heading_count = 0
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        anchor = values.get("id")
        if anchor:
            if anchor in self.anchors:
                self.duplicates.add(anchor)
            self.anchors.add(anchor)
        if tag == "h1":
            self.heading_count += 1
        for key in ("href", "src"):
            if key in values:
                self.links.append(values[key])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site_dir", type=Path)
    root = parser.parse_args().site_dir
    pages = {path: Page(path) for path in root.rglob("*.html")}
    if not pages:
        parser.error("No HTML pages found. Build the site first.")

    errors = []
    count = 0
    for path, page in sorted(pages.items()):
        relative = path.relative_to(root).as_posix()
        current = SITE + BASE + relative
        if page.heading_count != 1:
            errors.append(f"{relative} has {page.heading_count} H1 headings")
        for anchor in sorted(page.duplicates):
            errors.append(f"{relative} repeats ID {anchor!r}")

        for link in page.links:
            if not link or link == "#":
                errors.append(f"{relative} has an empty link")
                continue
            target = urlsplit(urljoin(current, link))
            if target.netloc != urlsplit(SITE).netloc or target.scheme not in {"http", "https"}:
                continue
            count += 1
            if not target.path.startswith(BASE):
                errors.append(f"{relative} → {link} escapes the Pages base path")
                continue
            destination = root / unquote(target.path.removeprefix(BASE))
            if destination.is_dir():
                destination /= "index.html"
            if not destination.is_file():
                errors.append(f"{relative} → {link} points to a missing file")
            elif target.fragment and (destination not in pages or unquote(target.fragment) not in pages[destination].anchors):
                errors.append(f"{relative} → {link} points to a missing fragment")

    for error in errors:
        print(error)
    print(f"Checked {count} internal references across {len(pages)} HTML pages. {len(errors)} errors.")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
