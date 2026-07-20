# Markdown TOC Generator — $12

## What you get

A zero-dependency, single-file Python CLI that inserts/updates a Table of Contents in any Markdown file by parsing its headings.

**Files included:**
- `toc_gen.py` — the core logic (stdlib only, ~150 lines)
- `cli.py` — Click wrapper for nicer UX (`pip install .` → `toc-gen`)
- `README.md` — full docs, GitHub Actions example, install options
- `pyproject.toml` / `requirements.txt` / `LICENSE`

## Why buy this?

**You're not buying code — you're buying time.**

| Task | Manual | This tool |
|------|--------|-----------|
| Add TOC to 1 file | ~3 min | 1 sec |
| Update TOC after edits | ~2 min | 1 sec |
| 50 files in `docs/` | ~2.5 hrs | 5 sec |
| Keep TOCs in sync in CI | Custom script | 3-line GH Action |

## Who this is for

- **Technical writers** maintaining 50+ page docs sites
- **Open-source maintainers** keeping READMEs in sync
- **Course creators** with many Markdown lessons
- **DevRel / content teams** publishing to GitBook, GitHub Pages, Docusaurus

## What makes it different

| Feature | `markdown-toc` (npm) | `doctoc` | **This tool** |
|---------|---------------------|----------|---------------|
| Dependencies | ~50 MB node_modules | ~30 MB | **0 bytes** (stdlib) |
| Install | `npm i` | `npm i -g` | `curl -O` or `pipx` |
| CI-friendly | ❌ heavy | ❌ heavy | ✅ 3-line GH Action |
| Single file | ❌ | ❌ | ✅ `toc_gen.py` |
| Idempotent markers | ✅ | ✅ | ✅ |
| Max heading depth | ✅ | ✅ | ✅ |

## Usage (30 seconds to value)

```bash
# One file
python toc_gen.py README.md

# Whole docs folder, max heading level 3
python toc_gen.py docs/ --recursive --max-level 3

# Preview changes
python toc_gen.py docs/ --recursive --dry-run
```

Add markers once:
```markdown
<!-- toc -->
<!-- tocstop -->
```

Run whenever. Done.

## License

MIT — use commercially, modify, bundle, resell.

## Support

Issues & PRs welcome at https://github.com/Kiendas25/markdown-toc-generator

**Tip jar (Solana USDC):** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`