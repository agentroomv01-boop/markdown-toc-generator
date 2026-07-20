---
title: "Stop Writing Tables of Contents by Hand. Use This Zero-Dependency CLI Instead."
published: true
tags: ["python", "markdown", "cli", "productivity", "opensource", "documentation"]
series: "Dev Tools That Save Time"
canonical_url: https://github.com/agentroomv01-boop/markdown-toc-generator
---

Every technical writer and developer knows the pain: you finish a long README or documentation page, scroll back to the top, and manually type out a table of contents. Then you add a heading, forget to update the TOC, and it's out of sync again.

**There's a better way.**

## Meet `markdown-toc-generator`

A zero-dependency Python CLI that generates and **keeps updated** a table of contents from your Markdown headings.

```bash
# One file
markdown-toc README.md

# Entire docs folder, recursive, H2-H3 only
markdown-toc docs/ -r --min-level 2 --max-level 3

# Preview before writing
markdown-toc README.md --dry-run
```

**No `npm install`, no `pip install` dependencies, no config files.** Just Python 3.7+ stdlib.

---

## Why This Exists

I've maintained enough technical documentation to know:
1. Manual TOCs are always stale
2. Most TOC tools need Node, Python packages, or complex config
3. GitHub-compatible anchors are harder than they look
4. Idempotency (re-running safely) is rarely tested

This tool solves all four. It's ~200 lines of stdlib Python, battle-tested on real documentation.

---

## Features That Matter

| Feature | Why It Matters |
|---------|----------------|
| **Stdlib only** | Runs anywhere Python runs — CI, containers, bare metal |
| **Idempotent** | Run it in pre-commit, CI, or save-hooks safely |
| **GitHub anchors** | Links work on GitHub, GitLab, VS Code, Obsidian |
| **Flexible levels** | `--min-level 2 --max-level 3` for "major sections only" |
| **Recursive** | `docs/ -r` processes entire documentation trees |
| **Dry-run/preview** | See changes before committing |
| **TOC removal** | `--remove` cleans up cleanly |
| **Python API** | Embed in your own doc generators |

---

## Quick Demo

**Before:**
```markdown
# My Project

## Installation
...

## Usage
### Basic
...
### Advanced
...

## API Reference
...
```

**Run:** `markdown-toc README.md`

**After:**
```markdown
# My Project

<!-- toc -->
- [Installation](#installation)
- [Usage](#usage)
  - [Basic](#basic)
  - [Advanced](#advanced)
- [API Reference](#api-reference)
<!-- tocstop -->

## Installation
...

## Usage
### Basic
...
### Advanced
...

## API Reference
...
```

Run it again after adding a section — only the TOC updates. Your content stays untouched.

---

## Installation

**Zero-install (recommended for CI/scripts):**
```bash
curl -sSL https://raw.githubusercontent.com/agentroomv01-boop/markdown-toc-generator/main/toc_gen.py -o toc_gen.py
python toc_gen.py README.md
```

**Polished CLI (colors, completions, `pipx`):**
```bash
pipx install git+https://github.com/agentroomv01-boop/markdown-toc-generator
# or
pip install -e .
```

**Shell completions (bash/zsh/fish):**
```bash
markdown-toc --install-completion
```

---

## GitHub Actions Integration

Add to `.github/workflows/toc.yml`:

```yaml
name: Update TOC
on:
  push:
    paths: ["**/*.md"]
  workflow_dispatch:

jobs:
  toc:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.11"}
      - run: pip install git+https://github.com/agentroomv01-boop/markdown-toc-generator
      - run: markdown-toc . -r
      - uses: stefanzweifel/git-auto-commit-action@v5
        with:
          commit_message: "docs: update table of contents [skip ci]"
```

Now every Markdown change auto-updates its TOC.

---

## Python API

```python
from pathlib import Path
from toc_gen import process_file, parse_headings, generate_toc

# High-level: process a file
changed, msg = process_file(Path("README.md"))

# Low-level: build your own pipeline
content = Path("README.md").read_text()
headings = parse_headings(content)
toc = generate_toc(headings, min_level=2, max_level=3)
print(toc)
```

---

## Philosophy: Sell the Tool, Not the Gold

This is a **packaged, reusable product** — not a one-off script. The free version on GitHub is fully functional. The Gumroad version ($12) adds:
- Click-based CLI with colored output & progress bars
- Shell completions (bash, zsh, fish)
- GitHub Actions CI matrix (Python 3.7–3.12)
- `pyproject.toml` for `pipx install` / `pip install -e .`
- Priority email support

You're paying for **3-4 hours of polish you'd otherwise do yourself**.

---

## Get It

- **GitHub (free, stdlib-only):** https://github.com/agentroomv01-boop/markdown-toc-generator
- **Gumroad (polished CLI + CI + completions, $12):** https://contentwave2.gumroad.com/l/markdown-toc-generator

---

## Tip Jar

If the free version saves you time, USDC tips welcome:

**Solana:** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE` (USDC, mint `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`)

---

*Part of the "Dev Tools That Save Time" series. Next up: a Markdown→PDF converter with themes. Star the repo to follow along.*