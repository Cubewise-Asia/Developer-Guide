"""Validate repository-local Markdown links and heading anchors."""

from __future__ import annotations

import pathlib
import re
import unicodedata
import urllib.parse


ROOT = pathlib.Path(__file__).resolve().parents[1]
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:")


def github_anchor(title: str) -> str:
    """Return the GitHub-style base anchor for a Markdown heading."""
    without_html = re.sub(r"<[^>]+>", "", title).strip().lower()
    normalized = unicodedata.normalize("NFKD", without_html)
    anchor = re.sub(r"[^\w\- ]", "", normalized, flags=re.UNICODE)
    return re.sub(r"-+", "-", anchor.replace(" ", "-"))


def collect_anchors(markdown: pathlib.Path) -> set[str]:
    """Collect anchors, including GitHub's suffix for duplicate headings."""
    anchors: set[str] = set()
    counts: dict[str, int] = {}

    for line in markdown.read_text(encoding="utf-8").splitlines():
        match = HEADING_PATTERN.match(line)
        if not match:
            continue

        base = github_anchor(match.group(2))
        count = counts.get(base, 0)
        counts[base] = count + 1
        anchors.add(base if count == 0 else f"{base}-{count}")

    return anchors


def validate() -> list[str]:
    """Return all invalid repository-local Markdown links."""
    markdown_files = sorted(path for path in ROOT.rglob("*.md") if ".git" not in path.parts)
    anchors_by_file = {path.resolve(): collect_anchors(path) for path in markdown_files}
    errors: list[str] = []

    for source in markdown_files:
        content = source.read_text(encoding="utf-8")
        for raw_target in LINK_PATTERN.findall(content):
            target = raw_target.strip()
            if target.startswith(EXTERNAL_PREFIXES):
                continue

            path_part, separator, anchor_part = target.partition("#")
            if path_part:
                decoded_path = urllib.parse.unquote(path_part)
                destination = (source.parent / decoded_path).resolve()
            else:
                destination = source.resolve()

            try:
                destination.relative_to(ROOT)
            except ValueError:
                errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {target}")
                continue

            if not destination.exists():
                errors.append(f"{source.relative_to(ROOT)}: missing target: {target}")
                continue

            if separator and anchor_part and destination in anchors_by_file:
                anchor = urllib.parse.unquote(anchor_part).lower()
                if anchor not in anchors_by_file[destination]:
                    errors.append(f"{source.relative_to(ROOT)}: missing anchor: {target}")

    return errors


if __name__ == "__main__":
    validation_errors = validate()
    if validation_errors:
        raise SystemExit("\n".join(validation_errors))
    print("All repository-local Markdown links and anchors resolve.")
