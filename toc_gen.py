#!/usr/bin/env python3
"""
toc_gen.py — Insert/update table of contents in Markdown files.
Zero dependencies, stdlib only.

Usage:
    python toc_gen.py file.md
    python toc_gen.py docs/ --recursive --max-depth 3
    python toc_gen.py file.md --title "Contents" --dry-run
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple, Optional
from urllib.parse import quote


# ─── Heading detection ──────────────────────────────────────────────────────
HEADING_RE = re.compile(r'^(#{1,6})\s+(.+?)\s*#*\s*$')

def parse_headings(content: str) -> List[Tuple[int, str, str]]:
    """
    Returns list of (level, raw_text, slug) for each heading.
    Slug is GitHub-compatible anchor.
    """
    headings = []
    for line in content.splitlines():
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            text = m.group(2).strip()
            # GitHub slug: lowercase, strip punctuation, spaces→dashes, dedupe handled later
            slug = re.sub(r'[^\w\s-]', '', text, flags=re.UNICODE).strip().lower()
            slug = re.sub(r'[\s-]+', '-', slug)
            headings.append((level, text, slug))
    return headings


def make_anchor_unique(slug: str, used: set) -> str:
    """Ensure anchor is unique by appending -1, -2..."""
    if slug not in used:
        used.add(slug)
        return slug
    n = 1
    while f"{slug}-{n}" in used:
        n += 1
    new_slug = f"{slug}-{n}"
    used.add(new_slug)
    return new_slug


# ─── TOC generation ─────────────────────────────────────────────────────────
def generate_toc(
    headings: List[Tuple[int, str, str]],
    max_depth: int = 3,
    title: str = "Table of Contents"
) -> str:
    """Generate markdown TOC from parsed headings."""
    if not headings:
        return f"## {title}\n\n*No headings found.*\n"

    used = set()
    lines = [f"## {title}\n"]

    for level, text, slug in headings:
        if level > max_depth:
            continue
        anchor = make_anchor_unique(slug, used)
        indent = "  " * (level - 1)
        lines.append(f"{indent}- [{text}](#{anchor})")

    return "\n".join(lines) + "\n"


# ─── File processing ────────────────────────────────────────────────────────
TOC_START = "<!-- toc -->"
TOC_END = "<!-- tocstop -->"

def insert_toc(content: str, toc_md: str) -> str:
    """Insert or replace TOC between markers."""
    pattern = re.compile(
        rf'{re.escape(TOC_START)}.*?{re.escape(TOC_END)}',
        re.DOTALL
    )
    replacement = f"{TOC_START}\n{toc_md}{TOC_END}"
    if pattern.search(content):
        return pattern.sub(replacement, content)
    else:
        # Insert after first heading if markers missing
        lines = content.splitlines()
        insert_idx = 0
        for i, line in enumerate(lines):
            if HEADING_RE.match(line):
                insert_idx = i + 1
                break
        lines.insert(insert_idx, replacement)
        return "\n".join(lines)


def process_file(
    path: Path,
    max_depth: int = 3,
    title: str = "Table of Contents",
    dry_run: bool = False,
    backup: bool = False
) -> Tuple[bool, str]:
    """
    Process a single markdown file.
    Returns (changed, message).
    """
    try:
        original = path.read_text(encoding="utf-8")
    except Exception as e:
        return False, f"❌ {path}: read error: {e}"

    headings = parse_headings(original)
    toc = generate_toc(headings, max_depth, title)
    updated = insert_toc(original, toc)

    if updated == original:
        return False, f"⏭️  {path}: no changes needed"

    if dry_run:
        return True, f"🔍 {path}: would update (dry-run)"

    if backup:
        path.with_suffix(path.suffix + ".bak").write_text(original, encoding="utf-8")

    try:
        path.write_text(updated, encoding="utf-8")
    except Exception as e:
        return False, f"❌ {path}: write error: {e}"

    return True, f"✅ {path}: updated ({len(headings)} headings, max depth {max_depth})"


def find_markdown_files(root: Path, recursive: bool) -> List[Path]:
    """Find .md files in directory or single file."""
    if root.is_file():
        return [root] if root.suffix.lower() in (".md", ".markdown") else []
    pattern = "**/*.md" if recursive else "*.md"
    return sorted(p for p in root.glob(pattern) if p.suffix.lower() in (".md", ".markdown"))


# ─── CLI ────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="Insert/update table of contents in Markdown files.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python toc_gen.py README.md
  python toc_gen.py docs/ --recursive --max-depth 3
  python toc_gen.py *.md --title "Contents" --dry-run
  python toc_gen.py guide.md --backup
        """
    )
    parser.add_argument("paths", nargs="+", help="Files or directories")
    parser.add_argument("-r", "--recursive", action="store_true",
                        help="Recurse into directories")
    parser.add_argument("-d", "--max-depth", type=int, default=3,
                        help="Maximum heading depth in TOC (default: 3)")
    parser.add_argument("-t", "--title", default="Table of Contents",
                        help="TOC title (default: 'Table of Contents')")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would change without writing")
    parser.add_argument("--backup", action="store_true",
                        help="Create .bak files before modifying")

    args = parser.parse_args()

    all_files = []
    for p in args.paths:
        path = Path(p)
        if not path.exists():
            print(f"❌ Not found: {p}", file=sys.stderr)
            continue
        all_files.extend(find_markdown_files(path, args.recursive))

    if not all_files:
        print("No markdown files found.", file=sys.stderr)
        sys.exit(1)

    changed = 0
    for f in all_files:
        ok, msg = process_file(f, args.max_depth, args.title, args.dry_run, args.backup)
        print(msg)
        if ok:
            changed += 1

    action = "would update" if args.dry_run else "updated"
    print(f"\n{changed} of {len(all_files)} file(s) {action}.")


if __name__ == "__main__":
    main()