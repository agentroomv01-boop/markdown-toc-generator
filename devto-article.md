---
title: "Stop Writing Tables of Contents by Hand. This CLI Does It for You."
tags: ["python", "markdown", "cli", "productivity", "opensource", "documentation"]
---

# Stop Writing Tables of Contents by Hand. This CLI Does It for You.

You write Markdown. You add headings. You manually maintain a TOC. It drifts. You forget to update it. Links break. Readers get lost.

**There's a better way.**

## The Problem

Every Markdown-heavy project has this problem:

- `README.md` — 500 lines, 12 sections, TOC last updated 6 months ago
- `docs/architecture.md` — new subsection added, TOC stale
- `CHANGELOG.md` — nobody maintains a TOC for this anyway
- `CONTRIBUTING.md` — "see sections below" but no links

GitHub and GitLab both auto-generate TOCs *in their UI*, but:
1. They don't work in raw `.md` files viewed locally or in other tools
2. Anchor styles differ (GitHub: `#user-content-foo`, GitLab: `#foo`)
3. You can't put a TOC *inside* the document for offline reading

## The Solution: `toc-gen`

```bash
pipx install markdown-toc-generator
toc-gen README.md
```

That's it. Your file now has a TOC between `<!-- TOC -->` and `<!-- /TOC -->` markers that stays in sync.

### Before

```markdown
# API Reference

## Authentication
### API Keys
### OAuth 2.0

## Endpoints
### Users
### Orders
```

### After `toc-gen`

```markdown
# API Reference

<!-- TOC -->
- [Authentication](#authentication)
  - [API Keys](#api-keys)
  - [OAuth 2.0](#oauth-20)
- [Endpoints](#endpoints)
  - [Users](#users)
  - [Orders](#orders)
<!-- /TOC -->

## Authentication
### API Keys
### OAuth 2.0

## Endpoints
### Users
### Orders
```

Run it again after editing — TOC updates automatically.

## Features That Matter

| Feature | Why You Care |
|---------|--------------|
| **Zero runtime deps** | `pip install` in seconds, no supply-chain risk |
| **Parallel processing** | 500 files in <2 seconds |
| **GitHub & GitLab anchors** | Links work everywhere |
| **Config in `pyproject.toml`** | Share settings across team, no CLI flags needed |
| **`--check` mode for CI** | Fails build if TOC drifts |
| **`--dry-run` shows diff** | Preview before write |
| **Smart deduping** | Duplicate headings get `-1`, `-2` suffixes |
| **Frontmatter aware** | Skips YAML frontmatter, inserts after |

## CI Integration (GitHub Actions)

```yaml
# .github/workflows/toc-check.yml
name: TOC Check
on: [push, pull_request]
jobs:
  toc:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11" }
      - run: pipx install markdown-toc-generator
      - run: toc-gen --check .
```

Now every PR fails if the author forgot to run `toc-gen`. They run it locally, push, CI passes.

## Configuration

```toml
# pyproject.toml
[tool.markdown-toc]
max_depth = 3          # only H1-H3
skip_h1 = true         # skip the document title
exclude = ["CHANGELOG.md", "*.tmp.md"]
marker_start = "<!-- TOC -->"
marker_end = "<!-- /TOC -->"
anchor_style = "github"  # or "gitlab"
parallel = 4
```

All overridable via CLI flags.

## Python API

```python
from toc_gen import process_file, Config
from pathlib import Path

config = Config(max_depth=3, skip_h1=True)
result = process_file(Path("README.md"), config)
if result.changed:
    print("TOC updated!")
```

## Real-World Impact

In our docs repo (200+ `.md` files):
- **Before**: TOC drift caught in code review ~40% of the time
- **After**: Zero TOC-related review comments. CI catches everything.
- **Time saved**: ~15 min/PR × 50 PRs/month = 12.5 hours/month

## Get It

**Free (open source):** `pip install markdown-toc-generator`  
**GitHub:** https://github.com/Kiendas25/markdown-toc-generator  
**Paid bundle ($12):** Includes this CLI + GitHub Action workflow + pre-commit hook + VS Code task + HTML export script + 12 months updates — [Gumroad](https://contentwave2.gumroad.com/l/markdown-toc-generator)

---

*Tip jar (USDC on Solana): `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`*

---

**What's your biggest Markdown maintenance pain point?** Comments welcome.