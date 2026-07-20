# Markdown TOC Generator — $12

**Zero-dependency Python CLI that inserts/updates a table of contents in Markdown files from their headings. Stdlib only — no dependencies.**

## What you get

- **`toc_gen.py`** — Single-file core module (stdlib only). Import and use in your own scripts.
- **`cli.py`** — Click wrapper with `--min-level`, `--max-level`, `--dry-run`, `--print-toc`, custom markers.
- **`pyproject.toml`** — Install as `markdown-toc` CLI via `pip install -e .`
- **`README.md`** — Full docs, usage examples, API reference.
- **MIT License** — Use commercially, modify, distribute.

## Why buy this?

- **Saves 30–60 min per repo** setting up auto-TOC in CI/CD, docs pipelines, or contributor workflows.
- **Zero deps** — no supply-chain risk, no `pip install` failures, works in air-gapped environments.
- **GitHub-compatible anchors** — matches GitHub's heading-link algorithm exactly.
- **CI/CD ready** — `--dry-run` for PR checks, `--print-toc` for sidebar generation.
- **Custom markers** — fit any doc template (`<!-- toc:start -->`, `{{TOC}}`, etc.).

## Who this is for

- Docs engineers maintaining large Markdown repos (Docusaurus, MkDocs, GitBook, Hugo, Jekyll)
- Open-source maintainers who want auto-TOC in CONTRIBUTING.md, README.md, CHANGELOG.md
- Technical writers automating TOC insertion in CI
- Anyone tired of manually updating markdown tables of contents

## Usage

```bash
# Zero-install
python toc_gen.py docs/*.md --min-level 2 --max-level 3

# Installed CLI
pip install -e .
markdown-toc README.md --dry-run
markdown-toc docs/*.md --marker-start "<!-- toc:start -->" --marker-end "<!-- toc:end -->"
```

## API

```python
from toc_gen import extract_headings, generate_toc, insert_toc, process_file
from pathlib import Path

# One-liner
process_file(Path("README.md"))

# Or build your own pipeline
content = Path("README.md").read_text()
headings = extract_headings(content)
toc = generate_toc(headings, min_level=2, max_level=4)
new_content = insert_toc(content, toc)
```

## What's in the box

| File | Lines | Purpose |
|------|-------|---------|
| `toc_gen.py` | ~180 | Core logic (extract, generate, insert) |
| `cli.py` | ~50 | Click CLI wrapper |
| `README.md` | ~120 | Full docs |
| `pyproject.toml` | ~35 | Packaging |
| `requirements.txt` | 1 | Optional Click dep |
| `LICENSE` | ~20 | MIT |

## Wallet (USDC on Solana)

`49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE` (SPL mint `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`)

---

**Price: $12** — One-time purchase, lifetime updates, MIT licensed.