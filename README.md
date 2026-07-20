# markdown-toc-generator

Zero-dependency CLI tool that generates and updates Markdown table of contents from headings. Stdlib-only, fast, zero deps.

## Features

- **Zero dependencies** — Pure Python standard library only
- **Idempotent** — Run repeatedly, only updates when headings change
- **GitHub-compatible anchors** — Uses GitHub's slug algorithm for links
- **Flexible heading range** — Include only H2-H3, H1-H6, or any range
- **Recursive directory processing** — Process entire docs folders at once
- **Dry-run mode** — Preview changes before writing
- **TOC removal** -- Remove existing TOC with `--remove`
- **Single file or batch** — Works on one file or entire directories

## Installation

```bash
# No installation needed - run directly with Python
python toc_gen.py README.md

# Or install via pip for the `markdown-toc` command
pip install -e .
```

## Quick Start

```bash
# Update TOC in a single file
python toc_gen.py README.md

# Process all .md files in a directory recursively
python toc_gen.py docs/ -r

# Only include H2 and H3 headings
python toc_gen.py README.md --min-level 2 --max-level 3

# Preview changes without writing
python toc_gen.py README.md --dry-run

# Remove existing TOC
python toc_gen.py README.md --remove
```

## CLI Options

```
usage: toc_gen.py [-h] [-r] [--pattern PATTERN] [--min-level MIN_LEVEL]
                  [--max-level MAX_LEVEL] [--dry-run] [--remove] [--preview]
                  paths [paths ...]

Generate/update Markdown Table of Contents from headings. Zero dependencies, stdlib only.

positional arguments:
  paths                 Files or directories to process

options:
  -h, --help            show this help message and exit
  -r, --recursive       Process directories recursively
  --pattern PATTERN     File pattern (default: *.md)
  --min-level MIN_LEVEL Minimum heading level (default: 1)
  --max-level MAX_LEVEL Maximum heading level (default: 6)
  --dry-run             Preview changes without writing
  --remove              Remove existing TOC instead of updating
  --preview             Show generated TOC for first file without writing
  --version             show program's version number and exit
```

## How It Works

The tool inserts a TOC between two HTML comment markers:

```markdown
<!-- toc -->
- [Introduction](#introduction)
- [Features](#features)
  - [Fast](#fast)
  - [Zero Dependencies](#zero-dependencies)
<!-- tocstop -->
```

On subsequent runs, it replaces the content between these markers, preserving any manual edits outside them.

## GitHub-Compatible Anchors

Headings are converted to anchors using GitHub's algorithm:
- Lowercase
- Spaces/underscores → hyphens
- Non-alphanumeric characters removed
- Leading/trailing hyphens trimmed

Example: `## Hello World!` → `#hello-world`

## Python API

```python
from toc_gen import process_file, parse_headings, generate_toc

# Process a file
changed, msg = process_file(Path("README.md"))

# Or use lower-level functions
content = Path("README.md").read_text()
headings = parse_headings(content)
toc = generate_toc(headings, min_level=2, max_level=3)
```

## Requirements

- Python 3.7+
- No external dependencies

## License

MIT License - see [LICENSE](LICENSE) for details.

## Support

If this tool saves you time, consider [buying the Gumroad version](https://contentwave2.gumroad.com/l/markdown-toc-generator) ($12) which includes:
- Click-based CLI with colored output
- Shell completions (bash, zsh, fish)
- GitHub Actions workflow for CI
- Priority support

**Solana USDC tips welcome:** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`