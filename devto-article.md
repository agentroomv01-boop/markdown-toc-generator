---
title: "Stop Writing Tables of Contents by Hand. Use This 150-Line CLI Instead."
tags: ["python", "opensource", "productivity", "markdown", "cli", "documentation"]
---

Stop writing tables of contents by hand. Use this 150-line CLI instead.

---

## The problem

You write a solid README or docs page. It has 12 headings. You manually write a TOC:

```markdown
- [Installation](#installation)
- [Usage](#usage)
  - [Quick start](#quick-start)
  - [Configuration](#configuration)
- [API Reference](#api-reference)
```

Then you edit a heading. The anchor changes. The TOC breaks. You fix it manually. Again.

Multiply by 50 files in your `docs/` folder. It's tedious, error-prone, and a waste of brain cycles.

## The fix: `markdown-toc-generator`

A **zero-dependency, single-file Python script** that parses your headings and inserts/updates a TOC between `<!-- toc -->` and `<!-- tocstop -->` markers.

```bash
# One file
python toc_gen.py README.md

# Entire docs folder, max heading level 3
python toc_gen.py docs/ --recursive --max-level 3

# Preview changes first
python toc_gen.py docs/ --recursive --dry-run
```

### Install (pick one)

```bash
# Zero-install: just download the file
curl -O https://raw.githubusercontent.com/Kiendas25/markdown-toc-generator/main/toc_gen.py
chmod +x toc_gen.py

# Or with pip (includes Click CLI wrapper)
pip install git+https://github.com/Kiendas25/markdown-toc-generator.git
# Then: toc-gen README.md --recursive --max-level 3
```

### How it works

1. Add markers once to your Markdown:
   ```markdown
   # My Doc

   <!-- toc -->
   <!-- tocstop -->

   ## Section 1
   ```

2. Run the tool. It fills in the TOC:
   ```markdown
   # My Doc

   <!-- toc -->

   - [Section 1](#section-1)
     - [Subsection 1.1](#subsection-11)

   <!-- tocstop -->

   ## Section 1
   ```

3. Edit headings freely. Re-run. TOC updates in place.

### Why not `markdown-toc` (npm) or `doctoc`?

| Tool | Install size | CI-friendly | Single file |
|------|-------------|-------------|-------------|
| `markdown-toc` | ~50 MB node_modules | ❌ | ❌ |
| `doctoc` | ~30 MB node_modules | ❌ | ❌ |
| **This** | **0 bytes (stdlib)** | ✅ 3-line GH Action | ✅ |

```yaml
# .github/workflows/toc.yml
- run: pip install git+https://github.com/Kiendas25/markdown-toc-generator.git
- run: toc-gen . --recursive
- uses: stefanzweifel/git-auto-commit-action@v5
```

### Features

- **Idempotent markers** — run it 100 times, TOC updates cleanly
- **GitHub-compatible anchors** — works in GitHub, GitLab, Bitbucket, VS Code, Obsidian, Docusaurus, GitBook
- **Configurable depth** — `--max-level 3` skips H4–H6
- **Dry-run mode** — `--dry-run` previews changes
- **Recursive** — `--recursive` walks directories
- **No markers? No problem** — inserts after first heading (or at top)

## Get it

**Free (open source):** https://github.com/Kiendas25/markdown-toc-generator

**Paid ($12 — packaged with Click CLI, pyproject.toml, MIT license, ready to resell/bundle):** https://contentwave2.gumroad.com/l/markdown-toc-generator

Both include the same core `toc_gen.py`. The paid version saves you 10 minutes of packaging if you want to bundle it.

---

**Tip jar (Solana USDC):** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`

*Built because I got tired of fixing TOCs by hand. Hope it saves you time too.*