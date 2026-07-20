Stop copying TOCs by hand. This 300-line stdlib script inserts and updates them automatically.

---

## The problem

You have a Markdown file. You need a table of contents. You could:

1. **Copy-paste headings manually** — breaks every time you edit
2. **Install pandoc** — 200 MB, Haskell runtime, LaTeX dependencies, overkill
3. **Use an npm package** — `markdown-toc` pulls 50 MB of node_modules
4. **Write a regex script** — breaks on nested headings, special chars, GitHub anchors

**There's a better way.**

## The fix: `toc_gen.py`

A **single-file Python script** (stdlib only, ~300 lines) that:

- Parses headings (`#` through `######`)
- Generates GitHub-compatible anchor links
- Inserts/updates TOC between `<!-- toc -->` and `<!-- tocstop -->` markers
- Configurable max depth, custom title
- Batch processes directories recursively
- Dry-run preview, backup option
- Works as library (`import toc_gen`) or CLI
- **Zero dependencies** — runs on any Python 3.8+

```bash
# Zero-install: download and run
curl -O https://raw.githubusercontent.com/Kiendas25/markdown-toc-generator/main/toc_gen.py
python toc_gen.py README.md

# Or install the polished CLI
pip install git+https://github.com/Kiendas25/markdown-toc-generator.git
mdtoc README.md
```

### Real-world example

```bash
# Your docs tree
docs/
├── getting-started.md
├── api/
│   ├── auth.md
│   └── endpoints.md
└── guides/
    ├── deploy.md
    └── troubleshooting.md

# One command → all TOCs updated in place
python toc_gen.py docs/ --recursive --max-depth 3
```

## Why not pandoc / markdown-toc / roll-your-own?

| Tool | Install | GFM anchors | Idempotent | Dry-run | CI-friendly |
|------|---------|-------------|------------|---------|-------------|
| Pandoc | 200 MB | ⚠️ | ❌ | ❌ | ❌ |
| markdown-toc (npm) | 50 MB node_modules | ✅ | ✅ | ❌ | ✅ |
| Custom regex | — | ❌ | ❌ | ❌ | — |
| **This tool** | **< 1 MB** | ✅ | ✅ | ✅ | ✅ |

## Features in detail

### GitHub-flavored anchors
Matches GitHub's slug algorithm: lowercase, strip punctuation, spaces→dashes, deduplicate (`heading`, `heading-1`, `heading-2`).

```markdown
## API Reference
## API Reference   ← becomes #api-reference-1
```

### Idempotent — run anytime
Markers delimit the TOC region. Re-running replaces, never duplicates.

```markdown
<!-- toc -->
## Table of Contents
- [Section 1](#section-1)
<!-- tocstop -->
```

### Configurable depth & title
```bash
python toc_gen.py docs/ --max-depth 4 --title "Contents"
```

### Dry-run & backup
```bash
python toc_gen.py *.md --dry-run      # preview
python toc_gen.py guide.md --backup   # safety net
```

### Library usage
```python
from toc_gen import parse_headings, generate_toc, insert_toc

content = Path("doc.md").read_text()
headings = parse_headings(content)
toc = generate_toc(headings, max_depth=3, title="Contents")
updated = insert_toc(content, toc)
Path("doc.md").write_text(updated)
```

## GitHub Actions (3 lines)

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

## Get it

**Free (open source):** https://github.com/Kiendas25/markdown-toc-generator

**Paid ($12 — packaged with Click CLI, pyproject.toml, MIT license, ready to resell/bundle):** https://contentwave2.gumroad.com/l/markdown-toc-generator

Both include the same core `toc_gen.py`. The paid version saves you 10 minutes of packaging if you want to bundle it.

---

**Tip jar (Solana USDC):** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`

*Built because pandoc is overkill when you just want a TOC.*