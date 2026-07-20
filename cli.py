#!/usr/bin/env python3
"""
Click-based CLI wrapper for toc_gen.py.
Provides a polished command-line interface.
"""

import sys
from pathlib import Path

import click

# Import the core functions
sys.path.insert(0, str(Path(__file__).parent))
from toc_gen import (
    process_file,
    process_directory,
    parse_headings,
    generate_toc,
    insert_toc,
    remove_toc,
    TOC_START_MARKER,
    TOC_END_MARKER,
)


@click.command(
    name="markdown-toc",
    help="Generate/update Markdown Table of Contents from headings. Zero dependencies, stdlib only.",
    context_settings=dict(help_option_names=["-h", "--help"]),
)
@click.argument(
    "paths",
    nargs=-1,
    required=True,
    type=click.Path(exists=True, path_type=Path),
)
@click.option(
    "-r", "--recursive",
    is_flag=True,
    help="Process directories recursively",
)
@click.option(
    "--pattern",
    default="*.md",
    show_default=True,
    help="File pattern to match",
)
@click.option(
    "--min-level",
    type=click.IntRange(1, 6),
    default=1,
    show_default=True,
    help="Minimum heading level to include",
)
@click.option(
    "--max-level",
    type=click.IntRange(1, 6),
    default=6,
    show_default=True,
    help="Maximum heading level to include",
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Preview changes without writing",
)
@click.option(
    "--remove",
    is_flag=True,
    help="Remove existing TOC instead of updating",
)
@click.option(
    "--preview",
    is_flag=True,
    help="Show generated TOC for first file without writing",
)
@click.version_option(version="1.0.0", prog_name="markdown-toc")
def cli(paths, recursive, pattern, min_level, max_level, dry_run, remove, preview):
    """Main CLI entry point."""
    
    if preview and len(paths) > 1:
        click.echo("--preview only works with a single file", err=True)
        sys.exit(1)
    
    total_changed = 0
    total_files = 0
    
    for path in paths:
        if path.is_file():
            total_files += 1
            
            if preview:
                # Show preview
                content = path.read_text(encoding='utf-8')
                headings = parse_headings(content)
                if headings:
                    toc = generate_toc(headings, min_level, max_level)
                    click.echo(f"=== Preview for {path} ===")
                    click.echo(toc or "(no headings in range)")
                else:
                    click.echo(f"No headings found in {path}")
                continue
            
            changed, msg = process_file(
                path, min_level, max_level, dry_run, remove
            )
            click.echo(msg)
            if changed:
                total_changed += 1
                
        elif path.is_dir():
            results = process_directory(
                path, pattern, recursive,
                min_level, max_level, dry_run, remove
            )
            total_files += len(results)
            for changed, msg in results:
                click.echo(msg)
                if changed:
                    total_changed += 1
        else:
            click.echo(f"Warning: {path} does not exist", err=True)
    
    if preview:
        return
    
    if dry_run:
        click.echo(f"\nDry run complete: {total_changed} of {total_files} files would be changed")
    else:
        click.echo(f"\nDone: {total_changed} of {total_files} files changed")
    
    sys.exit(0)


# Also expose as a module for programmatic use
@click.group()
def main():
    """Markdown TOC Generator - Zero-dependency CLI tool."""
    pass


main.add_command(cli, name="toc")


if __name__ == "__main__":
    cli()