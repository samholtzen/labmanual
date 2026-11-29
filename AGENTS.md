# AGENTS.md

Working notes for agent sessions in this repo, and a reference for contributors. It is committed, and excluded from the published site in `myst.yml`, so it is not a page on the website.

## What this repo is

A gentle introductory primer for general bioengineers who are new to the wet lab. The long-term goal is a lightweight living textbook. It is published at <https://labmanual.io> on GitHub Pages. It is all Markdown and images. A static site is built from it with Jupyter Book 2 via `tools/site/build.py` (see `tools/site/README.md`).

There is no linter, but there are automated checks: the build fails on any warning (an unresolved `{term}`, a cross-reference that does not resolve) and on any link to a page or image that does not exist. `.github/workflows/build.yml` runs that build on every pull request, and `.github/workflows/deploy.yml` runs it and publishes on every push to `main`.

## Layout

| Path | Purpose |
| --- | --- |
| `README.md` | The GitHub landing page, and the table of contents. The site's home page includes it, so it is also reader-facing prose |
| `index.md` | The site's home page. Includes `README.md` in two pieces, with the unit cards in place of README's plain table of contents |
| `myst.yml` | Site settings and the table of contents (`toc:`), at the repo root. Only files listed under `toc:` are published |
| `units/` | Textbook units (background and concepts). Each unit is a directory whose `index.md` is the unit introduction, and each chapter is one `.md` file inside it, e.g. `units/bacteria/strain-selection.md`. `units/foundations/` holds techniques shared by several units, and `units/glossary.md` is a single page |
| `protocols/` | Step-by-step protocols, linked from chapters |
| `media/` | Figures |
| `tools/site/` | Static-site build (Markdown to HTML), plus the theme overrides and the not-found page. Output goes to `_build/html/`, which is git-ignored |
| `.github/workflows/` | The pull-request build and the deploy to GitHub Pages |

File names use hyphens, never underscores: Jupyter Book turns an underscore in a path into a hyphen in the address, so an underscore makes a file and its address disagree. A page's published address comes from its path, so renaming a published page breaks saved links; add an entry to the `REDIRECTS` table in `tools/site/build.py` when that happens.

## What agents may change

**Without asking**, as accurate copy editing or infrastructure only:

- Typos
- Broken links
- Repo infrastructure

**Never change prose or scientific claims.** Agents act as a redundancy for technical terms: check terminology and accuracy, then report concerns to the human instead of rewriting.

**New technical claims need a source.** Do not add a claim or citation unprompted. Suggest it with its source, and add it only after the human gives the go-ahead.

**Figures** are drawn by hand in Affinity Designer. Never add a figure. Remove one only with the human's consent.

## Content conventions

- **Voice:** first-person, informal, and encouraging, written for someone new to the lab. Match it in any text the human asks for.
- **Bold** important terms on first use. These are candidates for linking to a future `glossary` file, which does not exist yet.
  - Infrastructure note: the glossary now exists, at `units/glossary.md`. Definitions live in `:::{glossary}` blocks under a letter heading, and pages link to them with the `{term}` role (`` {term}`buffer` ``, or `` {term}`Bunsen burners <Bunsen burner>` `` for different link text). A `{term}` with no matching definition fails the build. Whether a term should be bolded, linked, or both is the human's call.
- **Numbering:** do not number headings by hand (no `1.1.2`). Reading order comes from the `toc:` list in `myst.yml` at the repo root, so refer to other sections by name. Use standard Markdown headings, and ordered lists for steps. Figures are numbered automatically from their `:label:`, so do not write "Figure 1" into a heading or caption by hand.
- **Protocols** stay generic, with optional notes on the knobs each lab can turn. Do not add lab-specific details such as where reagents are stored.
- **Structure:** the guide is organized as units (directories under `units/`) split into chapters (one `.md` file each, with a single `#` title). New topics get a chapter file inside an existing unit, or a new unit directory with an `index.md`. Add `protocols/` pages if needed (protocols stay flat, one file each), a `- file:` entry under `toc:` in `myst.yml`, a README table of contents entry, and a matching line in that unit's card in `index.md`. Techniques that several units rely on go in `units/foundations/`. See `tools/site/README.md`.
- **Links and images** use root-relative paths (`/media/x.png`, `/units/x/index.md`), which is what the built site expects. Do not convert paths in bulk unless asked.

## Workflow

- Work on a topic branch, never directly on `main`.
- Push the branch and open a PR.
- **Never merge or close a PR.** That is the human's job.

## Before opening a PR

1. Run the build: `python3 tools/site/build.py`. It must finish with no errors. It fails on any warning, on an unresolved `{term}` or cross-reference, and on any link to a page or image that does not exist, naming the file and line to fix. The same build runs on the pull request.
2. Preview the rendered pages with `python3 tools/site/build.py --serve` (<http://localhost:3000>), including tables and `$...$` math. The preview server skips the checks above, so run a normal build too.
