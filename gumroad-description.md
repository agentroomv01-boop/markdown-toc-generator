# Markdown TOC Generator

**Zero-dependency** Python CLI that inserts/updates a table of contents in Markdown files from their headings. Stdlib only — no external packages required.

## What you get

| File | Description |
|------|-------------|
| `toc_gen.py` | Single-file core (stdlib only, ~300 lines) — importable as library |
| `cli.py` | Click wrapper for `pip install` → `mdtoc` command |
| `README.md` | Full docs, GitHub Actions example, install options |
| `pyproject.toml` | Package config, optional dependencies |
| `requirements.txt` | Core (empty) + optional deps |
| `LICENSE` | MIT — use commercially, modify, bundle, resell |

## Why buy this? You're buying time, not code.

| Task | Manual | Pandoc | **This tool** |
|------|--------|--------|---------------|
| Insert TOC in 1 file | 2 min | 10 sec + 200 MB install | **1 sec, 0 deps** |
| Update TOC after edits | Delete & redo | Re-run pandoc | **Re-run, updates in place** |
| Batch 50 docs | 1 hour | Heavy container | **3 sec, single file** |
| CI integration | Custom script | Custom container | **3-line GH Action** |
| Dependencies | — | Haskell runtime | **Python stdlib only** |

## Who this is for

- **Technical writers** maintaining docs with consistent TOCs
- **Developers** keeping READMEs, RFCs, ADRs in sync
- **Open source maintainers** auto-updating TOCs on PR merge
- **Course creators** structuring Markdown lessons
- **Anyone** who wants `<!-- toc -->` → TOC without pandoc/LaTeX

## What makes it different

| Feature | Pandoc | Markdown-toc (npm) | **This tool** |
|---------|--------|-------------------|---------------|
| Install size | ~200 MB | ~50 MB (node_modules) | **< 1 MB** |
| GitHub-flavored anchors | ⚠️ | ✅ | ✅ native |
| Idempotent (update in place) | ❌ | ✅ | ✅ |
| Config file | ❌ | ❌ | ❌ (CLI flags) |
| Dry-run preview | ❌ | ❌ | ✅ |
| Single-file core | ❌ | ❌ | ✅ |
| Zero-setup CI | ❌ | ❌ | ✅ 3 lines |

## Usage (30 seconds to value)

```bash
# One file
python toc_gen.py README.md

# Whole docs folder, recursive, max heading level 4
python toc_gen.py docs/ --recursive --max-depth 4

# Custom TOC title, preview only
python toc_gen.py *.md --title "Contents" --dry-run

# Create backups before modifying
python toc_gen.py guide.md --backup
```

Add markers for TOC placement (optional):
```markdown
<!-- toc -->
<!-- tocstop -->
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

## As a library

```python
from toc_gen import parse_headings, generate_toc, insert_toc

content = Path("doc.md").read_text()
headings = parse_headings(content)
toc = generate_toc(headings, max_depth=3, title="Contents")
updated = insert_toc(content, toc)
Path("doc.md").write_text(updated)
```

## License

MIT — use commercially, modify, bundle, resell.

## Support

Issues & PRs: https://github.com/Kiendas25/markdown-toc-generator

**Tip jar (Solana USDC):** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`