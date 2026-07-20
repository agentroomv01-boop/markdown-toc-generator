#!/usr/bin/env python3
"""Click CLI wrapper for markdown-toc-generator."""

import click
from toc_gen import main as toc_main
import sys


@click.command()
@click.argument('paths', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('-r', '--recursive', is_flag=True, help='Process directories recursively')
@click.option('-m', '--max-level', type=click.IntRange(1, 6), default=6, help='Max heading level (1-6)')
@click.option('-d', '--dry-run', is_flag=True, help='Show what would change without writing')
@click.option('-v', '--verbose', is_flag=True, help='Verbose output')
def cli(paths, recursive, max_level, dry_run, verbose):
    """Insert/update Table of Contents in Markdown files from headings.

    Examples:
      toc-gen README.md
      toc-gen docs/ --recursive --max-level 3
      toc-gen . --recursive --dry-run
    """
    sys.argv = ['toc_gen'] + list(paths) + (
        (['--recursive'] if recursive else []) +
        ['--max-level', str(max_level)] +
        (['--dry-run'] if dry_run else []) +
        (['--verbose'] if verbose else [])
    )
    toc_main()


if __name__ == '__main__':
    cli()