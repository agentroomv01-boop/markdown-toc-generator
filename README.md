# markdown-toc-generator

A fast, zero-runtime-dependency CLI that inserts or updates a table of contents in Markdown files by parsing their headings. Built for docs repos, changelogs, READMEs, and any Markdown-heavy project.

## Features

- **Zero runtime deps** — stdlib only (optional `tomli` for Python <3.11)
- **Parallel processing** — handles hundreds of files in seconds
- **Smart TOC insertion** — uses `<!-- TOC -->` / `<!-- /TOC -->` markers; creates them if missing
- **GitHub & GitLab anchor styles** — compatible with both rendering engines
- **Config via `pyproject.toml`** — set it once, forget it
- **Dry-run & check modes** — perfect for CI/CD
- **Exit codes for automation** — `0` = ok, `1` = error, `2` = changes would be made

## Installation

```bash
pip install markdown-toc-generator
# or
pipx install markdown-toc-generator
```

## Quick Start

```bash
# Process a single file
toc-gen README.md

# Process all .md files in a directory (recursive)
toc-gen docs/

# Dry-run to see what would change
toc-gen --dry-run docs/

# Check mode for CI (exit code 2 if changes needed)
toc-gen --check docs/
```

Add markers to your Markdown where you want the TOC:

```markdown
# My Document

<!-- TOC -->
<!-- /TOC -->

## Section One
### Subsection A
### Subsection B

## Section Two
```

Run `toc-gen` and it becomes:

```markdown
# My Document

<!-- TOC -->
- [Section One](#section-one)
  - [Subsection A](#subsection-a)
  - [Subsection B](#subsection-b)
- [Section Two](#section-two)
<!-- /TOC -->

## Section One
### Subsection A
### Subsection B

## Section Two
```

## Configuration

Add to your `pyproject.toml`:

```toml
[tool.markdown-toc]
max_depth = 3           # 1-6, default 6
skip_h1 = true          # skip top-level heading, default false
exclude = ["CHANGELOG.md", "*.tmp.md"]  # glob patterns
marker_start = "<!-- TOC -->"
marker_end = "<!-- /TOC -->"
anchor_style = "github" # "github" | "gitlab"
parallel = 4            # worker threads
```

All options can be overridden via CLI flags.

## CLI Reference

```
toc-gen [OPTIONS] <FILE> [<FILE> ...]

Options:
  -c, --config PATH        Config file (default: pyproject.toml)
  --max-depth INT          Max heading depth 1-6
  --skip-h1                Skip H1 headings
  --exclude PATTERN        Exclude glob (repeatable)
  --marker-start TEXT      Start marker
  --marker-end TEXT        End marker
  --anchor-style github|gitlab
  --parallel INT           Worker threads
  --dry-run                Show diffs, don't write
  --check                  Exit 2 if files would change (CI)
  --version                Show version
  -h, --help               Show help
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0    | Success, no changes (or changes written) |
| 1    | Error (IO, parse, etc.) |
| 2    | `--check` or `--dry-run` and files would change |

Use `--check` in CI to fail when docs drift:

```yaml
# .github/workflows/docs-toc.yml
- name: Check TOC
  run: toc-gen --check .
```

## How It Works

1. **Parse** — reads file, strips YAML frontmatter
2. **Extract** — finds ATX headings (`#` to `######`), respects `max_depth` and `skip_h1`
3. **Anchor** — generates slugs matching GitHub/GitLab rendering
4. **Dedupe** — appends `-1`, `-2`… for duplicate headings
5. **Build** — creates nested Markdown list
6. **Insert** — replaces content between markers, or appends after frontmatter if markers absent

## Python API

```python
from toc_gen import process_file, Config
from pathlib import Path

config = Config(max_depth=3, skip_h1=True)
result = process_file(Path("README.md"), config)
if result.changed:
    print("TOC updated!")
```

## License

MIT © 2024