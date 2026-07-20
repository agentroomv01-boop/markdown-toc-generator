#!/usr/bin/env python3
"""
markdown-toc-generator - Insert/update table of contents in markdown files from headings.

Usage:
    toc-gen [options] <file> [<file> ...]
    toc-gen --config pyproject.toml [options] <file> [<file> ...]

Config (pyproject.toml):
    [tool.markdown-toc]
    max_depth = 3
    skip_h1 = true
    exclude = ["CHANGELOG.md", "*.tmp.md"]
    marker_start = "<!-- TOC -->"
    marker_end = "<!-- /TOC -->"
    anchor_style = "github"  # github | gitlab
    parallel = 4
"""

from __future__ import annotations

import argparse
import concurrent.futures
import difflib
import fnmatch
import os
import re
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

try:
    import tomli_w
except ImportError:
    tomli_w = None  # type: ignore


@dataclass
class Config:
    max_depth: int = 6
    skip_h1: bool = False
    exclude: list[str] = field(default_factory=list)
    marker_start: str = "<!-- TOC -->"
    marker_end: str = "<!-- /TOC -->"
    anchor_style: str = "github"
    parallel: int = 4

    @classmethod
    def from_pyproject(cls, path: Path) -> Config:
        if not path.exists():
            return cls()
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
            tool = data.get("tool", {}).get("markdown-toc", {})
            return cls(
                max_depth=tool.get("max_depth", 6),
                skip_h1=tool.get("skip_h1", False),
                exclude=tool.get("exclude", []),
                marker_start=tool.get("marker_start", "<!-- TOC -->"),
                marker_end=tool.get("marker_end", "<!-- /TOC -->"),
                anchor_style=tool.get("anchor_style", "github"),
                parallel=tool.get("parallel", 4),
            )
        except Exception:
            return cls()


@dataclass
class Heading:
    level: int
    text: str
    line_no: int
    anchor: str


@dataclass
class ProcessResult:
    file: Path
    changed: bool
    error: Optional[str] = None
    diff: str = ""


ANCHOR_RE_GITHUB = re.compile(r"[^\w\s-]")
ANCHOR_RE_GITLAB = re.compile(r"[^\w\s-]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FRONTMATTER_RE = re.compile(r"^---\n.*?\n---", re.DOTALL)


def slugify(text: str, style: str = "github") -> str:
    """Generate anchor slug from heading text."""
    # Remove markdown links, keep link text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Remove markdown formatting
    text = re.sub(r"[*_`~]", "", text)
    # Lowercase
    text = text.lower()
    # Replace spaces and special chars
    if style == "gitlab":
        text = re.sub(r"\s+", "-", text)
        text = re.sub(r"[^\w-]", "", text)
    else:  # github
        text = re.sub(r"\s+", "-", text)
        text = ANCHOR_RE_GITHUB.sub("", text)
    # Collapse multiple dashes
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def extract_headings(content: str, config: Config) -> list[Heading]:
    """Extract headings from markdown content, skipping frontmatter."""
    # Remove frontmatter
    content_no_fm = FRONTMATTER_RE.sub("", content)
    lines = content_no_fm.splitlines()
    headings = []
    seen_anchors: dict[str, int] = {}

    for i, line in enumerate(lines):
        m = HEADING_RE.match(line)
        if not m:
            continue
        level = len(m.group(1))
        if level > config.max_depth:
            continue
        if config.skip_h1 and level == 1:
            continue
        text = m.group(2).strip()
        base_anchor = slugify(text, config.anchor_style)
        # Handle duplicate anchors
        anchor = base_anchor
        count = seen_anchors.get(base_anchor, 0)
        if count > 0:
            anchor = f"{base_anchor}-{count}"
        seen_anchors[base_anchor] = count + 1
        # Line number in original content (approximate)
        orig_lines = content.splitlines()
        line_no = sum(1 for l in orig_lines[:i+1])
        headings.append(Heading(level=level, text=text, line_no=line_no, anchor=anchor))
    return headings


def generate_toc(headings: list[Heading], config: Config) -> str:
    """Generate TOC markdown from headings."""
    if not headings:
        return ""
    lines = []
    for h in headings:
        indent = "  " * (h.level - 1)
        lines.append(f"{indent}- [{h.text}](#{h.anchor})")
    return "\n".join(lines)


def find_toc_markers(content: str, config: Config) -> tuple[int, int] | None:
    """Find start and end marker positions in content. Returns (start_idx, end_idx) or None."""
    start_marker = config.marker_start
    end_marker = config.marker_end
    start_idx = content.find(start_marker)
    if start_idx == -1:
        return None
    end_idx = content.find(end_marker, start_idx + len(start_marker))
    if end_idx == -1:
        return None
    return (start_idx, end_idx + len(end_marker))


def insert_toc(content: str, toc: str, config: Config) -> str:
    """Insert or replace TOC between markers."""
    markers = find_toc_markers(content, config)
    start_marker = config.marker_start
    end_marker = config.marker_end

    if markers:
        start_idx, end_idx = markers
        # Replace existing TOC
        before = content[:start_idx + len(start_marker)]
        after = content[end_idx:]
        if toc:
            return f"{before}\n{toc}\n{after}"
        else:
            return f"{before}\n{after}"
    else:
        # No markers - append at end of frontmatter or beginning
        fm_match = FRONTMATTER_RE.match(content)
        if fm_match:
            insert_pos = fm_match.end()
            prefix = content[:insert_pos]
            suffix = content[insert_pos:]
        else:
            prefix = ""
            suffix = content

        if toc:
            toc_block = f"\n{start_marker}\n{toc}\n{end_marker}\n"
        else:
            toc_block = ""
        return f"{prefix}{toc_block}{suffix}"


def process_file(file_path: Path, config: Config, dry_run: bool = False) -> ProcessResult:
    """Process a single markdown file."""
    try:
        original = file_path.read_text(encoding="utf-8")
    except Exception as e:
        return ProcessResult(file=file_path, changed=False, error=str(e))

    headings = extract_headings(original, config)
    toc = generate_toc(headings, config)
    new_content = insert_toc(original, toc, config)

    if new_content == original:
        return ProcessResult(file=file_path, changed=False)

    if dry_run:
        # Generate unified diff
        diff = "\n".join(difflib.unified_diff(
            original.splitlines(),
            new_content.splitlines(),
            fromfile=str(file_path),
            tofile=str(file_path),
            lineterm=""
        ))
        return ProcessResult(file=file_path, changed=True, diff=diff)

    try:
        file_path.write_text(new_content, encoding="utf-8")
    except Exception as e:
        return ProcessResult(file=file_path, changed=False, error=str(e))

    return ProcessResult(file=file_path, changed=True)


def should_exclude(path: Path, patterns: list[str]) -> bool:
    name = path.name
    for pattern in patterns:
        if fnmatch.fnmatch(name, pattern) or fnmatch.fnmatch(str(path), pattern):
            return True
    return False


def find_markdown_files(paths: list[Path], exclude: list[str]) -> list[Path]:
    files = []
    for path in paths:
        if path.is_file() and path.suffix in (".md", ".markdown", ".mdx"):
            if not should_exclude(path, exclude):
                files.append(path)
        elif path.is_dir():
            for md_file in path.rglob("*.md"):
                if not should_exclude(md_file, exclude):
                    files.append(md_file)
            for md_file in path.rglob("*.markdown"):
                if not should_exclude(md_file, exclude):
                    files.append(md_file)
            for md_file in path.rglob("*.mdx"):
                if not should_exclude(md_file, exclude):
                    files.append(md_file)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Insert/update table of contents in markdown files from headings.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    parser.add_argument("files", nargs="*", type=Path, help="Markdown files or directories to process")
    parser.add_argument("--config", type=Path, default=Path("pyproject.toml"), help="Config file path")
    parser.add_argument("--max-depth", type=int, help="Maximum heading depth (1-6)")
    parser.add_argument("--skip-h1", action="store_true", help="Skip H1 headings")
    parser.add_argument("--exclude", action="append", default=[], help="Exclude pattern (can repeat)")
    parser.add_argument("--marker-start", help="TOC start marker")
    parser.add_argument("--marker-end", help="TOC end marker")
    parser.add_argument("--anchor-style", choices=["github", "gitlab"], help="Anchor link style")
    parser.add_argument("--parallel", type=int, help="Number of parallel workers")
    parser.add_argument("--dry-run", action="store_true", help="Show diffs without writing")
    parser.add_argument("--check", action="store_true", help="Exit with code 2 if files would change")
    parser.add_argument("--version", action="version", version="markdown-toc-generator 1.0.0")

    args = parser.parse_args()

    if not args.files:
        parser.error("At least one file or directory required")

    config = Config.from_pyproject(args.config)
    if args.max_depth is not None:
        config.max_depth = args.max_depth
    if args.skip_h1:
        config.skip_h1 = True
    if args.exclude:
        config.exclude.extend(args.exclude)
    if args.marker_start:
        config.marker_start = args.marker_start
    if args.marker_end:
        config.marker_end = args.marker_end
    if args.anchor_style:
        config.anchor_style = args.anchor_style
    if args.parallel:
        config.parallel = args.parallel

    files = find_markdown_files(args.files, config.exclude)
    if not files:
        print("No markdown files found", file=sys.stderr)
        return 1

    changed_count = 0
    error_count = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=config.parallel) as executor:
        futures = {executor.submit(process_file, f, config, args.dry_run): f for f in files}
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result.error:
                print(f"Error processing {result.file}: {result.error}", file=sys.stderr)
                error_count += 1
            elif result.changed:
                changed_count += 1
                if args.dry_run:
                    print(result.diff)
                else:
                    print(f"Updated: {result.file}")

    if args.dry_run or args.check:
        if changed_count > 0:
            print(f"\n{changed_count} file(s) would be updated", file=sys.stderr)
            return 2
        else:
            print("No changes needed", file=sys.stderr)
            return 0

    if error_count > 0:
        return 1

    print(f"Done. {changed_count} file(s) updated.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())