# Building the site

The Markdown files in this repo are the source of truth. [Jupyter Book 2](https://jupyterbook.org) turns them into a static website (plain HTML, CSS, and JS) that is published at <https://labmanual.io>. Site settings and the table of contents live in [`myst.yml`](../../myst.yml) at the repository root; this folder holds the build script and the theme overrides.

## Requirements

- Python 3.9 or newer
- [Node.js](https://nodejs.org), a current LTS release (`brew install node` on a Mac). Jupyter Book uses it to render pages.
- Internet access on the first run, to install Jupyter Book and download the site theme.

## Build

From the repository root:

```
python3 tools/site/build.py
```

The first run creates a local `.venv/` and installs the pinned Jupyter Book from `requirements.txt`. Output goes to `_build/html/`. Re-running is safe; it starts from a clean slate each time.

The build stops with an error if:

- Jupyter Book reports any warning, such as a `{term}` that is not in the glossary or a cross-reference that does not resolve, or
- a page links to a page or image that does not exist.

Fix the file and line named in the message, then rebuild.

## Preview while you write

```
python3 tools/site/build.py --serve
```

Then open <http://localhost:3000>. Pages reload as you save Markdown files. Stop the server with Ctrl+C. If a change to `myst.yml` or `style.css` doesn't show up, restart it.

The preview server skips the build checks, so run a normal build before you open a pull request.

## Deployment

Every push to `main` runs [`.github/workflows/deploy.yml`](../../.github/workflows/deploy.yml), which runs the build above and publishes `_build/html/` to GitHub Pages. Nothing needs to be uploaded by hand.

Every pull request runs [`.github/workflows/build.yml`](../../.github/workflows/build.yml), which runs the same build and publishes nothing. A pull request that breaks the build, a glossary term, or an internal link fails there, before review.

The site is built for `https://labmanual.io`. That address is written into the sitemap and `robots.txt`. If the address ever changes, pass `--site-url https://new.address` to `build.py` in the workflow.

## Pages that moved

GitHub Pages cannot send a real redirect, so `build.py` writes a small forwarding page at each old address listed in its `REDIRECTS` table. Add an entry whenever a published page's address changes, and keep the old entries: each one is the only thing standing between a link someone saved and a 404. The build fails if an entry points at a page that does not exist.

## What gets published

Only pages listed under `toc:` in `myst.yml`, plus the images they use. `index.md` is the home page; it pulls in `README.md`, so the GitHub landing page and the site's home page stay in sync. Notes and tooling (`CONTRIBUTING.md`, `tools/`, and so on) are listed under `exclude:` and never read.

`index.md` includes `README.md` in two pieces, cut at text markers, and puts the unit cards where README's plain table of contents sits. Those markers are quoted in `index.md`; if README's wording changes, the build fails and names the marker it could not find.

## How the content is laid out

The guide reads like a textbook: **units** (such as Bacterial Cell Culture) are split into **chapters** (such as Strain Selection).

- **A unit is a directory** under `units/`. Its `index.md` is the unit introduction, published at `/units/<unit>/`. Use lowercase names with hyphens (`mammalian-cells`).
- **A chapter is one Markdown file** inside its unit's directory, e.g. `units/bacteria/strain-selection.md`, published at `/units/bacteria/strain-selection/`. Each chapter has exactly one `#` heading, its title.
- **Protocols stay flat.** One file per protocol, directly in `protocols/`, so each keeps a short, stable address like `/protocols/pcr/`.
- **The glossary is one page**, `units/glossary.md`.
- **Cross-cutting techniques** that several units rely on (aseptic technique, gels, DNA quantification, and so on) go in the `foundations` unit.
- **Reading order comes from `toc:`** in `myst.yml`, not from filenames or heading numbers. Do not number headings by hand. Each page gets "Previous" and "Next" links in that order.

A page's address comes from its path: `protocols/t4-ligase.md` becomes `/protocols/t4-ligase/`, and `units/cloning/index.md` becomes `/units/cloning/`. Use hyphens, not underscores, in a file name. Jupyter Book turns an underscore in a path into a hyphen in the address, so an underscore makes the file and its address disagree.

## Add a page

To add a chapter to an existing unit:

1. Add the Markdown file inside the unit's directory, e.g. `units/cloning/gibson.md`.
2. Add a `- file:` line for it in `myst.yml`, under that unit's `children:`, in reading order.
3. Add it under its unit in the table of contents in `README.md`, and to that unit's card in `index.md`.
4. Rebuild.

To add a new unit:

1. Create `units/<unit>/index.md`.
2. In `myst.yml`, under `Units`, add `- file: units/<unit>/index.md` with a `children:` list for its chapters.
3. Add it to the table of contents in `README.md` and add a card for it in `index.md`.
4. Rebuild.

To add a protocol:

1. Add the Markdown file to `protocols/`.
2. Add a `- file:` line for it under `Protocols` in `myst.yml`.
3. Rebuild.

## Writing syntax

Pages are [MyST Markdown](https://mystmd.org/guide): ordinary Markdown plus a few extras. These are the ones this manual uses.

**Links to other pages** use the file path from the repository root:

```
See [Culturing *E. coli*](/units/bacteria/culture.md).
```

**Glossary terms.** Definitions live in `units/glossary.md`, inside a `:::{glossary}` block under each letter heading:

```
## B

:::{glossary}
Buffer
: A solution that resists changes in pH.

Bunsen burner
: —
:::
```

A term must have a definition; use `—` as a placeholder until it is written. Link to a term from any page with the `{term}` role. On the site, hovering the link shows the definition.

```
{term}`buffer`                       the link text matches the term
{term}`Bunsen burners <Bunsen burner>`   different link text, then the term
```

**Figures** get a number and a caption when they have a `:label:`:

```
:::{figure} /media/pcr.png
:label: fig-pcr
:alt: Polymerase chain reaction

Polymerase chain reaction
:::
```

Refer to it elsewhere with `[](#fig-pcr)`, which becomes "Figure 1".

**Math** goes between `$...$` (inline) or `$$...$$` (display), and is typeset when the site is built.

**Asides** written as `>` blockquotes appear as a tinted note.

## What is in this folder

| File | Purpose |
| --- | --- |
| `build.py` | The build and preview command described above |
| `requirements.txt` | The pinned Jupyter Book version |
| `style.css` | Theme overrides: colors (light and dark), fonts, asides, figures, cards |
| `sidebar-footer.md` | The line at the bottom of the left sidebar |
| `404.html` | The "Page not found" page. Plain HTML with its own copy of the site colors and fonts, so update it if `style.css` changes |

## Upgrading

- **Jupyter Book:** change the version in `requirements.txt`, rebuild, and click through the site. The build reinstalls it automatically when that file changes.
- **The site theme** is pinned to a commit of [myst-templates/book-theme](https://github.com/myst-templates/book-theme) in `myst.yml` (`site: template:`), because the theme has no tagged releases. To upgrade, replace the commit hash with a newer one from that repo's `main` branch, rebuild, and check the pages, especially in dark mode, since `style.css` overrides the theme's colors.
