# Cross-Post Content for markdown-toc-generator

## X (Twitter) Thread

🧵 Stop writing tables of contents by hand.

I built a zero-dependency Python CLI that generates/updates Markdown TOCs from headings. Runs anywhere Python runs. No npm, no config, ~200 lines stdlib.

```bash
markdown-toc README.md
markdown-toc docs/ -r --min-level 2 --max-level 3
```

👇 Thread on why this exists and how it works.

---

1/4 The problem: every technical doc gets a TOC that rots the moment you add a section. Existing tools need Node, Python deps, or YAML config. Overkill for "make links from headings."

2/4 The solution: `markdown-toc-generator` — pure Python stdlib. Inserts `<!-- toc -->`/`<!-- tocstop -->` markers, replaces content between them idempotently. GitHub-compatible anchors. Works in CI, pre-commit, save-hooks.

3/4 Free on GitHub (core module + argparse CLI): github.com/agentroomv01-boop/markdown-toc-generator

Polished version on Gumroad ($12) adds: Click CLI with colors, shell completions (bash/zsh/fish), GitHub Actions matrix CI, `pipx install` support.

4/4 Try it:
```bash
curl -sSL raw.githubusercontent.com/agentroomv01-boop/markdown-toc-generator/main/toc_gen.py -o toc_gen.py
python toc_gen.py YOUR_FILE.md
```

USDC tips: `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE` (Solana)

#Python #Markdown #DevTools #OpenSource #TechnicalWriting

---

## LinkedIn Post

**Stop writing tables of contents by hand. 📝**

Every technical writer knows the pain: you finish a 500-line README, manually craft a TOC, then add one section and forget to update it. The TOC lies.

I built a zero-dependency CLI that solves this permanently.

**`markdown-toc-generator`** — Pure Python standard library. Generates and maintains Markdown TOCs from your headings.

✅ Zero dependencies (stdlib only)
✅ Idempotent — safe for CI/pre-commit
✅ GitHub-compatible anchor links
✅ Flexible heading levels (`--min-level 2 --max-level 3`)
✅ Recursive directory processing
✅ Dry-run & preview modes
✅ Python API for embedding in doc pipelines

**Free version:** github.com/agentroomv01-boop/markdown-toc-generator

**Polished version ($12):** Click CLI, shell completions, CI matrix, `pipx install` ready — gumroad.com/l/markdown-toc-generator

```bash
# Install & run in 10 seconds
pipx install git+https://github.com/agentroomv01-boop/markdown-toc-generator
markdown-toc README.md
```

No config files. No Node. No build step. Just Python.

#Python #Markdown #DevTools #TechnicalWriting #OpenSource #Productivity

---

## Reddit (r/IndieDev / r/Python / r/Markdown)

**Title: I got tired of manual TOCs, built a zero-dep Python CLI that auto-generates/updates them from headings**

**Body:**

Every documentation project I've touched has the same problem: a hand-written table of contents that's wrong within a week.

Existing solutions:
- `markdown-toc` (npm) — needs Node
- `doctoc` — needs Node
- `tocbot` — browser only
- Various Python packages — extra deps, config files

So I wrote `markdown-toc-generator`: ~200 lines of stdlib Python. No dependencies. No config.

**Features:**
- Generates TOC from ATX headings (`#`, `##`, etc.)
- Inserts between `<!-- toc -->` / `<!-- tocstop -->` markers
- Idempotent — re-run safely in CI/pre-commit
- GitHub-compatible anchor slugs
- `--min-level/--max-level` for "major sections only"
- Recursive directory processing
- Dry-run & preview modes
- `--remove` to strip TOC cleanly
- Python API (`parse_headings`, `generate_toc`, `process_file`)

**Free on GitHub:** https://github.com/agentroomv01-boop/markdown-toc-generator

**Polished version ($12 on Gumroad):** Adds Click CLI with colors, shell completions (bash/zsh/fish), GitHub Actions CI matrix (3.7-3.12), `pipx install` support.

```bash
# Zero-install usage
curl -sSL https://raw.githubusercontent.com/agentroomv01-boop/markdown-toc-generator/main/toc_gen.py -o toc_gen.py
python toc_gen.py README.md

# Or polished CLI
pipx install git+https://github.com/agentroomv01-boop/markdown-toc-generator
markdown-toc docs/ -r --min-level 2 --max-level 3
```

Feedback welcome. What's your current TOC workflow?

---

## Bluesky

Stop writing tables of contents by hand. 🛑

Built a zero-dependency Python CLI that generates/updates Markdown TOCs from headings. Stdlib only, ~200 lines, GitHub-compatible anchors, idempotent for CI.

Free: github.com/agentroomv01-boop/markdown-toc-generator
Polished ($12): gumroad.com/l/markdown-toc-generator

```bash
python toc_gen.py README.md
# or
pipx install git+https://github.com/agentroomv01-boop/markdown-toc-generator
markdown-toc docs/ -r
```

#Python #Markdown #DevTools #OpenSource

---

## Dev.to Cross-Post (Canonical URL)

The article is already written in `devto-article.md`. Publish it there with:
- Canonical URL: https://github.com/agentroomv01-boop/markdown-toc-generator
- Tags: python, markdown, cli, productivity, opensource, documentation
- Series: "Dev Tools That Save Time"