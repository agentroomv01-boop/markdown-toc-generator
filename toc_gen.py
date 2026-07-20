#!/usr/bin/env python3
"""
markdown-toc-generator - Insert/update a Table of Contents in Markdown files from headings.
Single-file, stdlib-only CLI. No dependencies.
"""

import re
import sys
import argparse
from pathlib import Path
from typing import List, Tuple, Optional


HEADING_RE = re.compile(r'^(#{1,6})\s+(.+?)\s*$', re.MULTILINE)
TOC_START = '<!-- toc -->'
TOC_END = '<!-- tocstop -->'


def slugify(text: str) -> str:
    """Convert heading text to a GitHub-style anchor."""
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s-]+', '-', text)
    return text.strip('-')


def extract_headings(content: str) -> List[Tuple[int, str, str]]:
    """Return list of (level, text, slug) for all headings in content."""
    headings = []
    for match in HEADING_RE.finditer(content):
        level = len(match.group(1))
        text = match.group(2).strip()
        slug = slugify(text)
        headings.append((level, text, slug))
    return headings


def build_toc(headings: List[Tuple[int, str, str]], max_level: int = 6) -> str:
    """Build markdown TOC from headings."""
    if not headings:
        return ''
    lines = [TOC_START, '']
    for level, text, slug in headings:
        if level > max_level:
            continue
        indent = '  ' * (level - 1)
        lines.append(f'{indent}- [{text}](#{slug})')
    lines.extend(['', TOC_END])
    return '\n'.join(lines)


def insert_or_update_toc(content: str, max_level: int = 6) -> str:
    """Insert or update TOC between <!-- toc --> and <!-- tocstop --> markers."""
    headings = extract_headings(content)
    toc = build_toc(headings, max_level)

    if not toc:
        return content

    # Check if markers exist
    start_idx = content.find(TOC_START)
    end_idx = content.find(TOC_END)

    if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
        # Replace existing TOC
        before = content[:start_idx]
        after = content[end_idx + len(TOC_END):]
        return before + toc + after
    elif start_idx == -1 and end_idx == -1:
        # No markers: insert after first heading or at top
        first_heading = HEADING_RE.search(content)
        if first_heading:
            insert_pos = first_heading.end()
            return content[:insert_pos] + '\n\n' + toc + '\n' + content[insert_pos:]
        else:
            # No headings at all, prepend
            return toc + '\n\n' + content
    else:
        # Malformed markers - don't modify
        return content


def process_file(path: Path, max_level: int = 6, dry_run: bool = False) -> bool:
    """Process a single markdown file. Returns True if changed."""
    try:
        original = path.read_text(encoding='utf-8')
    except Exception as e:
        print(f"Error reading {path}: {e}", file=sys.stderr)
        return False

    updated = insert_or_update_toc(original, max_level)

    if updated != original:
        if not dry_run:
            try:
                path.write_text(updated, encoding='utf-8')
                print(f"Updated: {path}")
            except Exception as e:
                print(f"Error writing {path}: {e}", file=sys.stderr)
                return False
        else:
            print(f"Would update: {path}")
        return True
    return False


def main():
    parser = argparse.ArgumentParser(
        description='Insert/update Table of Contents in Markdown files.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s README.md
  %(prog)s docs/*.md --max-level 3
  %(prog)s . --recursive --dry-run
        """
    )
    parser.add_argument('paths', nargs='+', help='Markdown files or directories')
    parser.add_argument('-r', '--recursive', action='store_true', help='Process directories recursively')
    parser.add_argument('-m', '--max-level', type=int, default=6, help='Maximum heading level to include (1-6)')
    parser.add_argument('-d', '--dry-run', action='store_true', help='Show what would change without writing')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')

    args = parser.parse_args()

    if not 1 <= args.max_level <= 6:
        parser.error('--max-level must be between 1 and 6')

    files: List[Path] = []
    for p in args.paths:
        path = Path(p)
        if path.is_file():
            if path.suffix.lower() in ('.md', '.markdown'):
                files.append(path)
        elif path.is_dir() and args.recursive:
            files.extend(path.rglob('*.md'))
            files.extend(path.rglob('*.markdown'))
        elif path.is_dir() and not args.recursive:
            print(f"Skipping directory (use --recursive): {path}", file=sys.stderr)

    if not files:
        print("No markdown files found.", file=sys.stderr)
        sys.exit(1)

    changed = 0
    for f in sorted(set(files)):
        if process_file(f, args.max_level, args.dry_run):
            changed += 1

    if args.dry_run:
        print(f"\nDry run complete. {changed} file(s) would be updated.")
    else:
        print(f"\nDone. {changed} file(s) updated.")


if __name__ == '__main__':
    main()