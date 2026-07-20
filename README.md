# markdown-toc-generator

Zero-dependency Python CLI to insert/update a table of contents in Markdown files from their headings. Stdlib only — no dependencies.

## Features

- **Zero dependencies** — pure Python standard library
- **Inserts or updates** TOC between `<!-- toc -->` and `<!-- tocstop -->` markers
- **Configurable heading levels** — include only H1–H3, or H2–H6, etc.
- **GitHub-style anchors** — matches GitHub's anchor generation
- **Dry-run mode** — preview changes before writing
- **Single file or batch** — process one file or many at once
- **Print TOC to stdout** — use in scripts/pipelines

## Installation

```bash
# No install needed — run directly
python toc_gen.py README.md

# Or install as a CLI tool
pip install -e .
# Then: markdown-toc README.md
```

## Usage

```bash
# Update TOC in a single file
python toc_gen.py README.md

# Process multiple files
python toc_gen.py docs/*.md

# Only H2–H3 headings
python toc_gen.py README.md --min-level 2 --max-level 3

# Custom markers
python toc_gen.py README.md --marker-start "<!-- toc:start -->" --marker-end "<!-- toc:end -->"

# Dry run (preview changes)
python toc_gen.py README.md --dry-run

# Print TOC to stdout (don't modify file)
python toc_gen.py README.md --print-toc
```

### With Click CLI (after `pip install -e .`)

```bash
markdown-toc README.md --min-level 2 --max-level 3 --dry-run
```

## How It Works

1. Scans the Markdown file for ATX headings (`#` through `######`)
2. Generates GitHub-compatible anchors from heading text
3. Builds a nested bullet-list TOC
4. Inserts or replaces content between `<!-- toc -->` and `<!-- tocstop -->` markers
5. If markers don't exist, inserts TOC after the first heading

## Example

**Before:**
```markdown
# My Document

## Introduction
Content here.

## Features
### Feature A
### Feature B

## Conclusion
```

**After `python toc_gen.py README.md`:**
```markdown
# My Document

<!-- toc -->
- [Introduction](#introduction)
- [Features](#features)
  - [Feature A](#feature-a)
  - [Feature B](#feature-b)
- [Conclusion](#conclusion)
<!-- tocstop -->

## Introduction
Content here.

## Features
### Feature A
### Feature B

## Conclusion
```

## API Usage

```python
from toc_gen import extract_headings, generate_toc, insert_toc, process_file

content = Path('README.md').read_text()
headings = extract_headings(content)
toc = generate_toc(headings, min_level=1, max_level=3)
new_content = insert_toc(content, toc)
Path('README.md').write_text(new_content)
```

Or process files directly:
```python
from toc_gen import process_file
from pathlib import Path

process_file(Path('README.md'), min_level=1, max_level=6)
```

## Markers

Default markers:
- Start: `<!-- toc -->`
- End: `<!-- tocstop -->`

Customize with `--marker-start` and `--marker-end`.

## Requirements

- Python 3.8+
- No external dependencies

## License

MIT — see [LICENSE](LICENSE)

---

**Tip:** Add `<!-- toc -->` and `<!-- tocstop -->` to your Markdown templates to auto-maintain TOCs in CI/CD.

**Tip:** Use `--print-toc` in CI to generate a TOC for README badges or sidebar generation.