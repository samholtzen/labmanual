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

## Phase 2 — reader quality of life

- [ ] **Give every page its own meta description.** All 22 pages currently emit the same site-wide description, which is the single biggest discoverability problem. One line of frontmatter per page. **Good first task.**
- [ ] **Write real alt text for the five figures.** Each one's `alt` currently repeats its caption word for word, so screen-reader users get nothing. While there: the captions are two-to-four-word labels, and a textbook caption should let someone skim the figures alone and still learn something.
- [ ] **Stop using links as headings.** [`units/cloning/restriction-ligation.md`](units/cloning/restriction-ligation.md) and [`units/cloning/golden-gate.md`](units/cloning/golden-gate.md) use `### [Link](...)` for their protocol lists, which puts empty sections in the page outline. A plain list under one real heading fixes it.
- [ ] **Add a favicon.** The site currently serves the theme default, and [`tools/site/404.html`](tools/site/404.html) already points at `/favicon.ico`.
- [ ] **Add one social card image** (`og:image`), so a link pasted into Slack or Bluesky is not blank.
- [ ] **Check the site on a phone.** The media comparison table in [`units/bacteria/culture.md`](units/bacteria/culture.md) and the protocol reaction tables are the likely places for horizontal overflow.

## Phase 3 — contributor infrastructure

- [ ] **Settle on one protocol template and apply it to all five.** Heading levels disagree today: two protocols open with `### Components` (an `h3` directly under the title, skipping `h2`), three with `## Materials`, and [`protocols/pcr.md`](protocols/pcr.md) has a stray horizontal rule. Suggested shape: Materials, Time, Safety, Protocol, Expected result.
- [ ] **Add safety notes to the protocols.** The [pull request template](.github/pull_request_template.md) asks contributors for safety considerations, but none of the five existing protocols model what that looks like, and the text already implies real hazards: liquid nitrogen in [`units/mammalian-cells/storing.md`](units/mammalian-cells/storing.md), gel stains, Bunsen burners, trypsin and DMSO handling.
- [ ] **Add the missing incubation time** in step 5 of [`protocols/restriction-digest.md`](protocols/restriction-digest.md), which gives a temperature but no duration.
- [ ] **Add a credits page.** [`CONTRIBUTING.md`](CONTRIBUTING.md) promises that contributors are credited for their changes, and that promise has nowhere to live yet.
- [ ] **Add a `CITATION.cff`,** so the Manual can be cited properly.
- [ ] **Link `AGENTS.md` from `CONTRIBUTING.md`,** now that it is contributor-facing.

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
