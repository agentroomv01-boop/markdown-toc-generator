# markdown-toc-generator

**Zero-dependency** Python CLI to insert/update a table of contents in Markdown files from their headings. Stdlib only — no external packages required.

```
python toc_gen.py README.md                    # one file
python toc_gen.py docs/ --recursive --max-depth 3   # whole folder
python toc_gen.py *.md --title "Contents" --dry-run # preview changes
```

Or install the Click wrapper for a polished `mdtoc` command:

```bash
pip install -e .
mdtoc README.md
mdtoc docs/ --recursive
```

## Why this tool?

| Task | Manual | Pandoc | **This tool** |
|------|--------|--------|---------------|
| Insert TOC | Copy-paste headings | `--toc` but heavy | **1 command, 0 deps** |
| Update TOC | Delete & redo | Re-run pandoc | **Re-run, updates in place** |
| CI/CD | Custom script | Heavy container | **Single 300-line file** |
| Dependencies | — | ~200 MB (Haskell) | **Python stdlib only** |

## Features

- ✅ **Zero dependencies** — runs on any Python 3.8+
- ✅ **GitHub-flavored anchors** — matches GitHub's slug algorithm
- ✅ **Idempotent** — re-run anytime, TOC updates in place between `<!-- toc -->` and `<!-- tocstop -->`
- ✅ **Configurable depth** — `--max-depth 1..6`
- ✅ **Custom title** — `--title "Contents"`
- ✅ **Batch & recursive** — process entire doc trees
- ✅ **Dry-run & backup** — preview or safety-net before changes
- ✅ **Single-file core** — drop `toc_gen.py` anywhere, it works
- ✅ **Optional Click CLI** — polished UX with shell completion
- ✅ **MIT licensed** — use commercially, bundle, resell

## Install

### Zero-install (recommended for CI)
```bash
curl -O https://raw.githubusercontent.com/Kiendas25/markdown-toc-generator/main/toc_gen.py
python toc_gen.py README.md
```

### Packaged (with `mdtoc` command)
```bash
pip install git+https://github.com/Kiendas25/markdown-toc-generator.git
mdtoc README.md
```

## Usage

### Core script (stdlib only)
```bash
# Single file
python toc_gen.py README.md

# Directory, recursive, max heading level 4
python toc_gen.py docs/ --recursive --max-depth 4

# Custom TOC title, preview only
python toc_gen.py *.md --title "Contents" --dry-run

# Create backups before modifying
python toc_gen.py guide.md --backup
```

### Click CLI (`mdtoc`)
```bash
mdtoc README.md
mdtoc docs/ --recursive
mdtoc *.md --title "Contents" --dry-run
mdtoc guide.md --backup
```

## How it works

Add markers in your markdown where you want the TOC:

```markdown
# My Document

<!-- toc -->
<!-- tocstop -->

## Section 1
### Subsection 1.1
## Section 2
```

Run the tool:
```bash
python toc_gen.py mydoc.md
```

Result:
```markdown
# My Document

<!-- toc -->
## Table of Contents

- [Section 1](#section-1)
  - [Subsection 1.1](#subsection-11)
- [Section 2](#section-2)
<!-- tocstop -->

## Section 1
### Subsection 1.1
## Section 2
```

Re-run anytime — the TOC between the markers is replaced, not duplicated.

## Configuration

No config file needed. All options via CLI flags:

| Flag | Description | Default |
|------|-------------|---------|
| `-r, --recursive` | Recurse into directories | `false` |
| `-d, --max-depth N` | Max heading level in TOC | `3` |
| `-t, --title "Text"` | TOC heading text | `"Table of Contents"` |
| `--dry-run` | Preview changes, don't write | `false` |
| `--backup` | Create `.bak` files | `false` |

## As a library

```python
from toc_gen import parse_headings, generate_toc, insert_toc

content = Path("doc.md").read_text()
headings = parse_headings(content)
toc = generate_toc(headings, max_depth=3, title="Contents")
updated = insert_toc(content, toc)
Path("doc.md").write_text(updated)
```

## GitHub Actions

```yaml
name: Update TOCs
on:
  push:
    paths: ['**/*.md']
jobs:
  toc:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: curl -O https://raw.githubusercontent.com/Kiendas25/markdown-toc-generator/main/toc_gen.py
      - run: python toc_gen.py docs/ --recursive
      - uses: stefanzweifel/git-auto-commit-action@v5
```

## License

MIT — see [LICENSE](LICENSE).

## Related

- **markdown-to-pdf-converter** — GFM → PDF with themes, TOC, syntax highlighting
- **AI Coding Prompt Pack** — 73 prompts for debugging, testing, docs, review, API design, more
- **Technical Specification Template Pack** — 12 spec templates + Notion CSVs

---

**Tip jar (Solana USDC):** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`