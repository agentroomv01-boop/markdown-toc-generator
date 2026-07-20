#!/usr/bin/env python3
"""
Zero-dependency Markdown Table of Contents generator.
Inserts/updates a TOC in Markdown files from their headings.
Stdlib only, no external dependencies.
"""

import re
import sys
from pathlib import Path
from typing import List, Tuple, Optional


TOC_START_MARKER = "<!-- toc -->"
TOC_END_MARKER = "<!-- tocstop -->"


def slugify(text: str) -> str:
    """Generate GitHub-compatible anchor from heading text."""
    # Lowercase
    text = text.lower()
    # Replace spaces and underscores with hyphens
    text = re.sub(r'[\s_]+', '-', text)
    # Remove non-alphanumeric (except hyphens)
    text = re.sub(r'[^\w\-]', '', text)
    # Remove leading/trailing hyphens
    text = text.strip('-')
    return text


def parse_headings(content: str) -> List[Tuple[int, str, str]]:
    """
    Parse markdown headings from content.
    Returns list of (level, text, slug).
    """
    headings = []
    # Match ATX-style headings: # Heading
    pattern = re.compile(r'^(#{1,6})\s+(.+?)(?:\s+#+)?\s*$', re.MULTILINE)
    for match in pattern.finditer(content):
        level = len(match.group(1))
        text = match.group(2).strip()
        slug = slugify(text)
        headings.append((level, text, slug))
    return headings


def generate_toc(headings: List[Tuple[int, str, str]], min_level: int = 1, max_level: int = 6) -> str:
    """Generate markdown TOC from headings."""
    lines = []
    for level, text, slug in headings:
        if min_level <= level <= max_level:
            indent = "  " * (level - min_level)
            lines.append(f"{indent}- [{text}](#{slug})")
    return "\n".join(lines)


def insert_toc(content: str, toc: str) -> str:
    """Insert or replace TOC between markers."""
    # Check if markers exist
    start_idx = content.find(TOC_START_MARKER)
    end_idx = content.find(TOC_END_MARKER)
    
    if start_idx != -1 and end_idx != -1 and start_idx < end_idx:
        # Replace existing TOC
        before = content[:start_idx + len(TOC_START_MARKER)]
        after = content[end_idx:]
        return before + "\n\n" + toc + "\n\n" + after
    else:
        # Insert at the beginning after first heading or at top
        # Find first heading
        first_heading = re.search(r'^#{1,6}\s+.+$', content, re.MULTILINE)
        if first_heading:
            insert_pos = first_heading.end()
            return content[:insert_pos] + "\n\n" + TOC_START_MARKER + "\n\n" + toc + "\n\n" + TOC_END_MARKER + content[insert_pos:]
        else:
            # No headings, prepend
            return TOC_START_MARKER + "\n\n" + toc + "\n\n" + TOC_END_MARKER + "\n\n" + content


def remove_toc(content: str) -> str:
    """Remove TOC markers and content between them."""
    start_idx = content.find(TOC_START_MARKER)
    end_idx = content.find(TOC_END_MARKER)
    
    if start_idx != -1 and end_idx != -1 and start_idx < end_idx:
        return content[:start_idx] + content[end_idx + len(TOC_END_MARKER):]
    return content


def process_file(
    filepath: Path,
    min_level: int = 1,
    max_level: int = 6,
    dry_run: bool = False,
    remove: bool = False
) -> Tuple[bool, str]:
    """
    Process a single markdown file.
    Returns (changed, message).
    """
    try:
        content = filepath.read_text(encoding='utf-8')
    except Exception as e:
        return False, f"Error reading {filepath}: {e}"
    
    if remove:
        new_content = remove_toc(content)
        if new_content != content:
            if not dry_run:
                filepath.write_text(new_content, encoding='utf-8')
            return True, f"Removed TOC from {filepath}"
        return False, f"No TOC found in {filepath}"
    
    headings = parse_headings(content)
    if not headings:
        return False, f"No headings found in {filepath}"
    
    toc = generate_toc(headings, min_level, max_level)
    if not toc:
        return False, f"No headings in range {min_level}-{max_level} in {filepath}"
    
    new_content = insert_toc(content, toc)
    
    if new_content != content:
        if not dry_run:
            filepath.write_text(new_content, encoding='utf-8')
        return True, f"Updated TOC in {filepath}"
    
    return False, f"TOC already up to date in {filepath}"


def process_directory(
    directory: Path,
    pattern: str = "*.md",
    recursive: bool = False,
    min_level: int = 1,
    max_level: int = 6,
    dry_run: bool = False,
    remove: bool = False
) -> List[Tuple[bool, str]]:
    """Process all markdown files in a directory."""
    results = []
    if recursive:
        files = directory.rglob(pattern)
    else:
        files = directory.glob(pattern)
    
    for filepath in files:
        if filepath.is_file():
            changed, msg = process_file(filepath, min_level, max_level, dry_run, remove)
            results.append((changed, msg))
    
    return results


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Generate/update Markdown Table of Contents from headings. Zero dependencies, stdlib only.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s README.md                    # Update TOC in README.md
  %(prog)s docs/ -r                     # Process all .md files in docs/ recursively
  %(prog)s *.md --min-level 2 --max-level 3  # Only H2-H3 headings
  %(prog)s README.md --dry-run          # Preview changes without writing
  %(prog)s README.md --remove           # Remove existing TOC
        """
    )
    parser.add_argument('paths', nargs='+', help='Files or directories to process')
    parser.add_argument('-r', '--recursive', action='store_true', help='Process directories recursively')
    parser.add_argument('--pattern', default='*.md', help='File pattern (default: *.md)')
    parser.add_argument('--min-level', type=int, default=1, help='Minimum heading level (default: 1)')
    parser.add_argument('--max-level', type=int, default=6, help='Maximum heading level (default: 6)')
    parser.add_argument('--dry-run', action='store_true', help='Preview changes without writing')
    parser.add_argument('--remove', action='store_true', help='Remove existing TOC instead of updating')
    parser.add_argument('--version', action='version', version='%(prog)s 1.0.0')
    
    args = parser.parse_args()
    
    if args.min_level < 1 or args.min_level > 6:
        parser.error("--min-level must be between 1 and 6")
    if args.max_level < 1 or args.max_level > 6:
        parser.error("--max-level must be between 1 and 6")
    if args.min_level > args.max_level:
        parser.error("--min-level cannot exceed --max-level")
    
    total_changed = 0
    total_files = 0
    
    for path_str in args.paths:
        path = Path(path_str)
        
        if path.is_file():
            total_files += 1
            changed, msg = process_file(path, args.min_level, args.max_level, args.dry_run, args.remove)
            print(msg)
            if changed:
                total_changed += 1
        elif path.is_dir():
            results = process_directory(
                path, args.pattern, args.recursive,
                args.min_level, args.max_level, args.dry_run, args.remove
            )
            total_files += len(results)
            for changed, msg in results:
                print(msg)
                if changed:
                    total_changed += 1
        else:
            print(f"Warning: {path} does not exist", file=sys.stderr)
    
    if args.dry_run:
        print(f"\nDry run complete: {total_changed} of {total_files} files would be changed")
    else:
        print(f"\nDone: {total_changed} of {total_files} files changed")
    
    sys.exit(0 if total_changed >= 0 else 1)


if __name__ == "__main__":
    main()