# Roadmap

Where the Manual is headed, and what "finished enough to stop apologising for it" means. This is a working document: tick things off, add things, and reorder as priorities change. Anything here that touches prose in the units, protocols, or glossary is written by a human, per the [AI statement](CONTRIBUTING.md#ai-statement).

If you want to help, the items marked **good first task** need no special setup beyond a working build (see [`tools/site/README.md`](tools/site/README.md)).

## The minimum viable product

> A reader can land on any page from a search engine, understand where they are, follow the cloning arc end to end without hitting a dead end, and every term the prose links has a definition. No page advertises its own emptiness.

That is the target. Everything under "Not in the MVP" is deliberately deferred so the target stays reachable.

## Done

- **The home page no longer lists every unit twice.** `index.md` includes `README.md` in two pieces, cut at text markers, with the unit cards in place of README's plain list. GitHub keeps its table of contents; the site gets the cards.
- **Protocol addresses are stable.** Four of the five protocol files were renamed to hyphens (`pcr.md` already had none), and [`tools/site/build.py`](tools/site/build.py) publishes a forwarding page at each address the site used to serve. The `REDIRECTS` table there is the permanent record; the build fails if an entry points at a page that does not exist.
- **The duplicated "Figure 1" on the plasmid page is gone.** Figures are numbered automatically from their `:label:`, so captions and headings no longer do it by hand.
- **Pull requests are checked automatically.** [`.github/workflows/build.yml`](.github/workflows/build.yml) runs the strict build on every pull request. It fails on any warning, an unresolved `{term}`, a cross-reference that does not resolve, or a link to a page or image that does not exist.
- **Dead weight removed.** The superseded `lab_manual.md` monolith, the orphaned `media/under_construction.png`, and the stale MkDocs output.
- **`AGENTS.md` is tracked and current.** Recovered from the `miniprep` branch, updated for the Jupyter Book port, and now contributor-facing.
- **Two stale claims removed from README's Purpose**, which said only the cloning unit existed.
- **The glossary is written.** All 64 terms have real definitions; none are left as a `—` placeholder. Every chapter links into it with the `{term}` role, so a linked term shows its definition on hover, and the build fails on a `{term}` that has no entry.
- **The cloning protocol lists no longer use links as headings.** Both chapters use an ordered list under one heading, so the page outline has no empty sections.
- **The site has its own favicon,** from `tools/site/favicon.ico`.
- **Shared links have a social card.** `media/social-card.png` is the site-wide `og:image`. Pages with a figure show that figure instead.
- **All five figures have their own alt text,** instead of a copy of the caption. The captions are still open, below.
- **Every page now has its own meta description.**
- **The site works on a phone.**
- **Wrote fuller figure captions.** 
- **The five protocols share one skeleton.** All of them now open with `## Materials` and `## Protocol`; no heading skips a level, `protocols/pcr.md` has lost its stray horizontal rule, and the scrambled ordered lists in [`protocols/golden-gate.md`](protocols/golden-gate.md) and [`protocols/t4-ligase.md`](protocols/t4-ligase.md) count up properly in the source.
- **The Manual can be cited.** [`CITATION.cff`](CITATION.cff) gives GitHub's "Cite this repository" button an APA and BibTeX entry. It carries no `version:` or `date-released:`, because there are no tagged releases yet.
- **`AGENTS.md` is linked from `CONTRIBUTING.md`,** from the AI statement and from the development-environment section.
- **The credits page writes itself.** [`credits.md`](credits.md) lists everyone in the git history, including anyone named in a `Co-authored-by:` trailer, which is how to credit a person who sent text for a maintainer to commit. [`tools/site/credits.py`](tools/site/credits.py) regenerates it on every build, [`.mailmap`](.mailmap) merges one person's several addresses, and the workflows now check out the full history so the list is complete. Only the name and GitHub profile are published, never an email.
- **The contributor guide is a page on the site,** at [`/contribute/`](https://labmanual.io/contribute/), so a reader does not have to leave for GitHub to find it. [`contribute.md`](contribute.md) includes [`CONTRIBUTING.md`](CONTRIBUTING.md) rather than copying it, the same way `index.md` includes `README.md`, so there is still one file to edit. `CONTRIBUTING.md` is now rendered twice, so its relative links to files the site does not publish became absolute `github.com` URLs; `AGENTS.md` records that rule.
- **The restriction digest has its incubation time.** Step 6 of [`protocols/restriction-digest.md`](protocols/restriction-digest.md) now gives a duration as well as a temperature, with a note that it varies by enzyme.
- **There is a protocol template.** [`protocols/template.md`](protocols/template.md) is the skeleton a new protocol is copied from: all five sections in order, with guidance in `%` comments on what belongs in each. It is excluded from the site, so it is never published.
- **The five protocols are scaffolded for the sections they still need.** Time, Safety, and Expected result are present in each as `%` comment blocks marked `TODO`, with a prompt pointing at what in that protocol the section should cover. They are commented rather than left as empty headings, so no page advertises its own emptiness.

## Phase 3 — contributor infrastructure

- [ ] **Write the Time and Expected result sections.** The scaffolding is in place in all five protocols, so this is filling in blanks rather than restructuring: delete the `% ` from the block and write the lines. Expected result is the one that turns a recipe into something a beginner learns from, and the vector-only control in [`protocols/t4-ligase.md`](protocols/t4-ligase.md) finally pays off there. One decision to make while you are in [`protocols/pcr.md`](protocols/pcr.md): its `### Verification` steps are an expected result in all but name, so either move them or leave them and say what size band to look for.
- [ ] **Write the Safety sections.** The [pull request template](.github/pull_request_template.md) asks contributors for safety considerations, and none of the five protocols models what that looks like yet. Each now has a commented `% ## Safety` block naming what in that protocol to cover. The hazards the prose already implies: liquid nitrogen in [`units/mammalian-cells/storing.md`](units/mammalian-cells/storing.md), gel stains, Bunsen burners, trypsin and DMSO handling. "None beyond standard lab PPE" is a fine answer where it is true.

## Phase 4 — content

The MVP's content half. Ordered by how much the existing text already depends on it.

- [ ] **Close the cloning loop.** It currently ends at plating colonies, which leaves a reader holding plates with nothing to do next. Two chapters fix it:
  - [ ] **Plasmid purification (miniprep).** [`units/bacteria/strain-selection.md`](units/bacteria/strain-selection.md) tells the reader that bacteria are used to get plasmid yield, and then nothing explains how the DNA comes back out. The biggest structural hole in the Manual. Note: the unmerged `miniprep` branch already has a `units/cloning/dna.md` draft, a `units/cloning/plasmid-prep.md` stub, and a "this unit will cover" outline — start from those rather than from scratch.
  - [ ] **Checking that it worked.** Colony picking, colony PCR, diagnostic digest, and sequence verification. This is also where the vector-only control in [`protocols/t4-ligase.md`](protocols/t4-ligase.md) finally pays off.
- [ ] **Deliver two of the four pages Foundations advertises.** [`units/foundations/index.md`](units/foundations/index.md) promises gel electrophoresis, DNA quantification, cleanup, and solution math, and ships only aseptic technique. Write the two that existing protocols already assume, and leave the other two listed as coming:
  - [ ] **Gel electrophoresis** — [`protocols/pcr.md`](protocols/pcr.md) runs a gel and never explains one.
  - [ ] **DNA quantification** — every protocol specifies an amount in ng or pmol.
- [ ] **Add a "start here" reading path.** The four units read as parallel topics with no entry point, which is hardest on exactly the audience the Manual is for. One paragraph on the home page.

## Not in the MVP

Deliberately deferred. All good ideas; none of them block the target above. Kept so the list stays honest about scope:

Gibson and HiFi assembly, site-directed mutagenesis, recombination-based cloning, the enzyme toolbox (phosphatase, PNK, blunting, A-tailing), vector anatomy part two, in-silico construct design, antibiotic selection tables, blue/white screening, protein expression in *E. coli*, transfection, viral transduction, stable line generation, cell line identity and mycoplasma testing, reading a culture by eye, counting and viability, suspension and serum-free culture, primary and stem cells, pipetting, buffers, centrifugation, spectrophotometry and OD600, the cold chain, RNA work, protein work, microscopy, flow cytometry, CRISPR, lab notebooks, inventory and naming, experimental design, troubleshooting as a skill, lab safety onboarding, where protocols come from, getting materials, an equipment tour, yeast, cell-free systems, sequencing, and the bench-to-data handoff.

## Open items that need the maintainer's words

Prose in the Manual is written by a human, so these are not tasks a tool can take:

- [ ] **The README tagline** still opens with "currently *under construction*", which is the first thing a visitor to the site reads.
- [ ] **README's Purpose section** is down to one sentence after two stale claims were removed, and could use rounding out.
- [ ] **Reconcile bolding with glossary links.** `AGENTS.md` says to bold important terms on first use, and the glossary now uses the `{term}` role. Whether a term should be bolded, linked, or both is a style decision.
