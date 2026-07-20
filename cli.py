#!/usr/bin/env python3
"""
Click wrapper for markdown-toc-generator.
"""
import click
from toc_gen import main as toc_main, process_file, extract_headings, generate_toc
from pathlib import Path
import sys


@click.command()
@click.argument('files', nargs=-1, type=click.Path(exists=True, path_type=Path))
@click.option('--min-level', default=1, type=click.IntRange(1, 6), help='Minimum heading level (1-6)')
@click.option('--max-level', default=6, type=click.IntRange(1, 6), help='Maximum heading level (1-6)')
@click.option('--marker-start', default='<!-- toc -->', help='Start marker')
@click.option('--marker-end', default='<!-- tocstop -->', help='End marker')
@click.option('--dry-run', is_flag=True, help='Show changes without writing')
@click.option('--print-toc', is_flag=True, help='Print TOC to stdout instead of updating file')
def cli(files, min_level, max_level, marker_start, marker_end, dry_run, print_toc):
    """Insert/update table of contents in Markdown files from their headings."""
    if not files:
        click.echo('Error: At least one file required', err=True)
        sys.exit(1)
    
    changed = 0
    for path in files:
        if print_toc:
            content = path.read_text(encoding='utf-8')
            headings = extract_headings(content)
            toc = generate_toc(headings, min_level, max_level)
            click.echo(toc)
        else:
            if process_file(path, min_level, max_level, marker_start, marker_end, dry_run):
                changed += 1
                action = 'Would update' if dry_run else 'Updated'
                click.echo(f'{action}: {path}')
    
    if not print_toc:
        click.echo(f'Done. {changed} file(s) updated.')


if __name__ == '__main__':
    cli()