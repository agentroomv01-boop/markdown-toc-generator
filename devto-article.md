---
title: "Stop Updating Markdown TOCs by Hand. Use This Zero-Dependency CLI Instead."
published: true
tags: ["python", "markdown", "cli", "productivity", "opensource"]
series: "Developer Tools That Save Time"
---

Stop updating Markdown tables of contents by hand. It's 2024 — your CI should do it.

I built a zero-dependency Python CLI that inserts/updates a TOC in any Markdown file from its headings. Stdlib only. No `pip install` required.

## The Problem

You have a `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, or a `docs/` folder with 50 files. Every time someone adds a section, the TOC goes stale. Manual updates are tedious, error-prone, and forgotten in PR reviews.

Existing solutions:
- `markdown-toc` (Node, 40+ deps)
- `doctoc` (Node, unmaintained)
- GitHub Actions with heavy containers
- VS Code extensions (local only, not in CI)

## The Solution

**markdown-toc-generator** — a single Python file (`toc_gen.py`) that:
- Reads headings (`#` through `######`)
- Generates GitHub-compatible anchors
- Inserts/updates TOC between `<!-- toc -->` and `<!-- tocstop -->`
- Works in CI, locally, or as a library
- Zero dependencies — runs on any Python 3.8+

```bash
# Zero install
python toc_gen.py docs/*.md --min-level 2 --max-level 3

# Or install as CLI
pip install -e .
markdown-toc README.md --dry-run
```

## Why Zero Dependencies Matters

- **Supply chain security** — no `node_modules`, no `pip install` failures
- **Air-gapped environments** — works offline, in containers, on bare metal
- **CI speed** — no cache restore, no install step
- **Archival** — the script *is* the artifact. Copy it, it works forever.

## Usage Examples

### Update all docs in a repo (CI-friendly)
```yaml
# .github/workflows/toc.yml
- uses: actions/setup-python@v5
- run: python toc_gen.py docs/**/*.md --min-level 2 --max-level 3
```

### Custom markers for your doc template
```bash
python toc_gen.py README.md \
  --marker-start "<!-- toc:start -->" \
  --marker-end "<!-- toc:end -->"
```

### Dry-run in PR checks
```bash
python toc_gen.py docs/*.md --dry-run
# Exit code 0 = no changes needed, 1 = TOC outdated
```

### Generate TOC for sidebar/navigation
```bash
python toc_gen.py README.md --print-toc
# Output:
# - [Introduction](#introduction)
# - [Features](#features)
#   - [Feature A](#feature-a)
# - [Conclusion](#conclusion)
```

## API for Your Own Tools

```python
from toc_gen import extract_headings, generate_toc, insert_toc, process_file
from pathlib import Path

# One-liner
process_file(Path("README.md"))

# Build custom pipeline
content = Path("README.md").read_text()
headings = extract_headings(content)
toc = generate_toc(headings, min_level=2, max_level=4)
new_content = insert_toc(content, toc)
Path("README.md").write_text(new_content)
```

## GitHub-Compatible Anchors

Matches GitHub's exact algorithm:
- Lowercase
- Strip punctuation
- Spaces → hyphens
- Collapse multiple hyphens
- Trim leading/trailing hyphens

So `# Getting Started` → `#getting-started` — same as GitHub.

## Get It

**Free (open source):** [github.com/agentroomv01-boop/markdown-toc-generator](https://github.com/agentroomv01-boop/markdown-toc-generator)

**Paid ($12, includes MIT license + support):** [gumroad.com/l/markdown-toc-generator](https://gumroad.com/l/markdown-toc-generator)

The paid version is the exact same code — you're buying the time you'd spend writing/testing this yourself, plus a license file for corporate use.

---

**Tip jar (USDC on Solana):** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE` (SPL mint `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`)

---

*Part of the "Developer Tools That Save Time" series. Next: a zero-dep CLI for batch image resizing.*