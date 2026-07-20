#!/usr/bin/env python3
"""
cli.py — Click wrapper for toc_gen.
Provides a polished `mdtoc` command with shell completion.
"""

import sys
from pathlib import Path

import click

# Import the core logic
sys.path.insert(0, str(Path(__file__).parent))
from toc_gen import (
    find_markdown_files,
    process_file,
)


@click.command(
    context_settings={"help_option_names": ["-h", "--help"]},
    epilog="""
Examples:
  mdtoc README.md
  mdtoc docs/ --recursive --max-depth 4
  mdtoc *.md --title "Contents" --dry-run
  mdtoc guide.md --backup
""",
)
@click.argument("paths", nargs=-1, type=click.Path(exists=True, path_type=Path))
@click.option("-r", "--recursive", is_flag=True, help="Recurse into directories")
@click.option(
    "-d", "--max-depth", type=int, default=3, show_default=True,
    help="Maximum heading depth to include in TOC"
)
@click.option(
    "-t", "--title", default="Table of Contents", show_default=True,
    help="TOC title"
)
@click.option("--dry-run", is_flag=True, help="Show changes without writing")
@click.option("--backup", is_flag=True, help="Create .bak files before modifying")
@click.version_option(version="1.0.0", prog_name="mdtoc")
def cli(paths, recursive, max_depth, title, dry_run, backup):
    """Insert/update table of contents in Markdown files."""
    if not paths:
        click.echo("Error: Provide at least one file or directory.", err=True)
        sys.exit(1)

    all_files = []
    for p in paths:
        all_files.extend(find_markdown_files(p, recursive))

    if not all_files:
        click.echo("No markdown files found.", err=True)
        sys.exit(1)

    changed = 0
    for f in all_files:
        ok, msg = process_file(f, max_depth, title, dry_run, backup)
        click.echo(msg)
        if ok:
            changed += 1

    action = "would update" if dry_run else "updated"
    click.echo(f"\n{changed} of {len(all_files)} file(s) {action}.")


if __name__ == "__main__":
    cli()