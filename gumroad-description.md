# Markdown TOC Generator — Gumroad Product Description

## What You Get

A zero-dependency Python CLI tool that generates and maintains Markdown tables of contents automatically from your document headings.

**Included in this purchase:**
- `toc_gen.py` — Core single-file module (stdlib only, ~200 lines)
- `cli.py` — Click-powered CLI with colored output, shell completions, dry-run, preview
- `pyproject.toml` — Ready for `pip install -e .` or `pipx install`
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) — tests on Python 3.7-3.12
- Shell completion scripts for bash, zsh, fish
- MIT License
- This README with usage examples

## Why Buy This?

| Free Version | Gumroad Version ($12) |
|--------------|----------------------|
| Core `toc_gen.py` module | ✅ Everything in free + |
| Basic CLI (argparse) | ✅ Click CLI with colors, progress, completions |
| Manual install | ✅ `pipx install` / `pip install -e .` ready |
| No CI | ✅ GitHub Actions matrix testing 3.7-3.12 |
| No shell completions | ✅ bash/zsh/fish tab completion |
| Community support | ✅ Priority email support |

**Time saved:** ~3-4 hours of CLI polish, CI setup, and packaging work.

## Features

- **Zero dependencies** — Pure Python standard library
- **Idempotent** — Re-run safely; only updates when headings change
- **GitHub-compatible anchors** — Links work on GitHub, GitLab, VS Code, Obsidian
- **Flexible heading range** -- `--min-level 2 --max-level 3` for H2-H3 only
- **Recursive** — `markdown-toc docs/ -r` processes entire documentation trees
- **Dry-run & preview** — See changes before committing
- **TOC removal** — `--remove` strips TOC markers cleanly
- **Python API** — Import `process_file`, `parse_headings`, `generate_toc` in your own tools

## Quick Demo

```bash
# Install
pipx install git+https://github.com/agentroomv01-boop/markdown-toc-generator

# Use
markdown-toc README.md
markdown-toc docs/ -r --min-level 2 --max-level 3
markdown-toc README.md --dry-run
markdown-toc README.md --preview
```

## Who This Is For

- Technical writers maintaining long-form documentation
- Open source maintainers with README/CHANGELOG/CONTRIBUTING files
- Developers generating API docs from code comments
- Anyone writing Markdown with more than 3 headings

## License

MIT — use freely in commercial and personal projects. The Gumroad purchase supports ongoing maintenance and gets you the polished CLI + CI package.

---

**Solana USDC tips welcome:** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`