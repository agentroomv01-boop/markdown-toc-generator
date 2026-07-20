# markdown-toc-generator — CLI that writes your TOCs for you

**Price: $12**

---

## What you get

A single Python CLI (`toc-gen`) that reads your Markdown files, extracts headings, and inserts a formatted table of contents between `<!-- TOC -->` and `<!-- /TOC -->` markers. Run it once, add to CI, forget about manual TOC maintenance forever.

### The problem
- You write docs, READMEs, changelogs, specs in Markdown
- You manually maintain TOCs → they drift, break, get forgotten
- GitHub/GitLab render different anchor styles → links break across platforms
- CI can't catch "TOC missing for new section"

### The solution
```
toc-gen docs/          # updates all files
toc-gen --check docs/  # CI gate: fails if TOC stale
```

### Features
- **Zero runtime deps** — stdlib only (tomli for py<3.11)
- **Parallel** — 4 workers default, handles 500+ files in <2s
- **GitHub & GitLab anchors** — pick your target, links work everywhere
- **Config in pyproject.toml** — set once, share across team
- **Dry-run & check modes** — perfect for PR checks
- **Exit codes for automation** — 0=ok, 1=error, 2=would-change
- **Smart deduplication** — duplicate headings get `-1`, `-2` suffixes
- **Frontmatter aware** — skips YAML frontmatter, inserts TOC after
- **Marker-less fallback** — if no markers, appends after frontmatter

---

## Who this is for

- **Docs engineers** maintaining 50+ .md files
- **Open source maintainers** who want `README.md` TOCs auto-synced
- **Technical writers** using MkDocs, Docusaurus, GitBook, VitePress
- **DevOps** adding `--check` to CI to prevent TOC drift

---

## What's in the box

| File | Purpose |
|------|---------|
| `toc_gen.py` | Core logic (single file, ~300 lines) |
| `cli.py` | Entry point (`toc-gen` command) |
| `pyproject.toml` | Config + packaging |
| `README.md` | Full docs |
| `LICENSE` | MIT |
| `requirements.txt` | `tomli` for Python <3.11 |

---

## Install & run

```bash
pipx install markdown-toc-generator
# or
pip install markdown-toc-generator

toc-gen README.md
toc-gen --check docs/   # CI gate
```

---

## Example output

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
...
```

---

## CI example (GitHub Actions)

```yaml
- name: Check TOCs
  run: toc-gen --check .
```

Fails the build if any file needs a TOC update. Contributors run `toc-gen .` locally to fix.

---

## License

MIT — use in commercial projects, modify, distribute freely.

---

## Support

Issues & PRs: https://github.com/Kiendas25/markdown-toc-generator
Tips (USDC): `49NHJ5aUPpVwjMrHzgJt7pcYPCi7cxHUXVoEhgBPrAgE` (Solana)