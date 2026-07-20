#!/usr/bin/env python3
"""
markdown-toc-generator: Insert/update table of contents in Markdown files from headings.
Zero dependencies - stdlib only.
"""
import re
import sys
from pathlib import Path
from typing import List, Tuple


def extract_headings(content: str) -> List[Tuple[int, str, str]]:
    """Extract headings from markdown content. Returns list of (level, title, anchor)."""
    headings = []
    for line in content.splitlines():
        match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if match:
            level = len(match.group(1))
            title = match.group(2).strip()
            # Generate anchor like GitHub does
            anchor = title.lower()
            anchor = re.sub(r'[^\w\s-]', '', anchor)
            anchor = re.sub(r'[\s-]+', '-', anchor)
            anchor = anchor.strip('-')
            headings.append((level, title, anchor))
    return headings


def generate_toc(headings: List[Tuple[int, str, str]], min_level: int = 1, max_level: int = 6) -> str:
    """Generate markdown TOC from headings."""
    lines = []
    for level, title, anchor in headings:
        if min_level <= level <= max_level:
            indent = '  ' * (level - min_level)
            lines.append(f'{indent}- [{title}](#{anchor})')
    return '\n'.join(lines)


def insert_toc(content: str, toc: str, marker_start: str = '<!-- toc -->', marker_end: str = '<!-- tocstop -->') -> str:
    """Insert or replace TOC between markers."""
    pattern = re.escape(marker_start) + r'.*?' + re.escape(marker_end)
    replacement = f'{marker_start}\n{toc}\n{marker_end}'
    
    if re.search(pattern, content, re.DOTALL):
        return re.sub(pattern, replacement, content, flags=re.DOTALL)
    else:
        # Insert after first heading or at top
        lines = content.splitlines()
        insert_idx = 0
        for i, line in enumerate(lines):
            if line.startswith('#'):
                insert_idx = i + 1
                break
        lines.insert(insert_idx, replacement)
        return '\n'.join(lines)


def process_file(path: Path, min_level: int = 1, max_level: int = 6, 
                 marker_start: str = '<!-- toc -->', marker_end: str = '<!-- tocstop -->',
                 dry_run: bool = False) -> bool:
    """Process a single markdown file. Returns True if changed."""
    content = path.read_text(encoding='utf-8')
    headings = extract_headings(content)
    
    if not headings:
        return False
    
    toc = generate_toc(headings, min_level, max_level)
    new_content = insert_toc(content, toc, marker_start, marker_end)
    
    if new_content != content:
        if not dry_run:
            path.write_text(new_content, encoding='utf-8')
        return True
    return False


def main():
    import argparse
    parser = argparse.ArgumentParser(description='Insert/update TOC in Markdown files')
    parser.add_argument('files', nargs='+', type=Path, help='Markdown files to process')
    parser.add_argument('--min-level', type=int, default=1, help='Minimum heading level (1-6)')
    parser.add_argument('--max-level', type=int, default=6, help='Maximum heading level (1-6)')
    parser.add_argument('--marker-start', default='<!-- toc -->', help='Start marker')
    parser.add_argument('--marker-end', default='<!-- tocstop -->', help='End marker')
    parser.add_argument('--dry-run', action='store_true', help='Show changes without writing')
    parser.add_argument('--print-toc', action='store_true', help='Print TOC to stdout instead')
    args = parser.parse_args()
    
    changed = 0
    for path in args.files:
        if not path.exists():
            print(f'Not found: {path}', file=sys.stderr)
            continue
        if args.print_toc:
            content = path.read_text(encoding='utf-8')
            headings = extract_headings(content)
            toc = generate_toc(headings, args.min_level, args.max_level)
            print(toc)
        else:
            if process_file(path, args.min_level, args.max_level, 
                          args.marker_start, args.marker_end, args.dry_run):
                changed += 1
                action = 'Would update' if args.dry_run else 'Updated'
                print(f'{action}: {path}')
    
    if not args.print_toc:
        print(f'Done. {changed} file(s) updated.')


if __name__ == '__main__':
    main()