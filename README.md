# markdown-toc-generator

A zero-dependency, single-file CLI that inserts or updates a Table of Contents in Markdown files by parsing their headings.

## Features

- **Zero dependencies** — pure Python standard library
- **Single file** — `toc_gen.py` is all you need
- **Idempotent** — run it repeatedly; it updates the TOC in place
- **GitHub-style anchors** — compatible with GitHub, GitLab, Bitbucket, VS Code, Obsidian, etc.
- **Configurable depth** — `--max-level` to limit heading depth
- **Dry-run mode** — preview changes with `--dry-run`
- **Recursive** — process entire directories with `--recursive`

## Install

```bash
# Option 1: Download the single file
curl -O https://raw.githubusercontent.com/Kiendas25/markdown-toc-generator/main/toc_gen.py
chmod +x toc_gen.py

# Option 2: Install via pip (with Click CLI wrapper)
pip install git+https://github.com/Kiendas25/markdown-toc-generator.git
```

## Usage

```bash
# Single file
python toc_gen.py README.md

# Multiple files
python toc_gen.py docs/*.md

# Recursive directory
python toc_gen.py docs/ --recursive

# Limit heading depth (1-6)
python toc_gen.py README.md --max-level 3

# Dry run (preview changes)
python toc_gen.py docs/ --recursive --dry-run

# With Click wrapper (if installed via pip)
toc-gen README.md --recursive --max-level 3
```

## How It Works

Add these markers to your Markdown file where you want the TOC:

```markdown
# My Document

<!-- toc -->
<!-- tocstop -->

## Section 1
...
```

Run the tool and it will populate the TOC:

```markdown
# My Document

<!-- toc -->

- [Section 1](#section-1)
  - [Subsection 1.1](#subsection-11)

<!-- tocstop -->

## Section 1
...
```

Run again after editing headings — it updates in place.

### No markers? No problem.

If markers are missing, the tool inserts a TOC after the first heading (or at the top if no headings exist).

## GitHub Actions

Add to `.github/workflows/toc.yml` to keep TOCs updated on every push:

```yaml
name: Update TOC
on:
  push:
    paths:
      - '*.md'
      - 'docs/**/*.md'

jobs:
  toc:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.x'
      - run: pip install git+https://github.com/Kiendas25/markdown-toc-generator.git
      - run: toc-gen . --recursive
      - uses: stefanzweifel/git-auto-commit-action@v5
        with:
          commit_message: "docs: update table of contents"
```

## Tip for Writers

Add TOC markers to your template files once, then run `toc-gen` as part of your publishing pipeline. Your TOCs stay in sync automatically.

## License

MIT — see [LICENSE](LICENSE)

---

**Tip jar (Solana USDC):** `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE`