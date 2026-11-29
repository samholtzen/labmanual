---
title: The Lab Manual
site:
  hide_outline: true
---

% README.md is also the GitHub landing page, so the two stay in sync by
% including it here. Three things are on this page only and are not in
% README: the hero below, the "under construction" notice, and the unit
% cards. README's "# The Lab Manual" heading is also skipped, because this
% page's title already shows it, and its plain table of contents is
% replaced by the unit cards. To do that, README is included in two pieces,
% cut at the text markers named below, with the cards in between. Editing
% either marker's wording in README will break this page, so change it here
% too. Keep the cards and README's list in step when a unit or chapter is
% added.

::::{grid} 1 1 2 2
:class: lab-hero

:::{card}

A living, community-maintained guide to help bioengineers and new scientists get started in the wet lab.

[Foundations](/units/foundations/index.md)
[Glossary](/units/glossary.md)
:::

:::{card}

![The Lab Manual](/media/social-card.png)
:::

::::

% A one-column grid, not a bare card: this theme renders a class on a
% {grid} but drops one set on a {card}, so the grid is the only reliable
% place to hang a style hook.
::::{grid} 1 1 1 1
:class: lab-banner

:::{card}

**This guide is currently ***under construction*** and will (hopefully) contain a wealth of knowledge to help the fledgling scientist get started in the wet lab**
:::

::::

:::{include} README.md
:start-after: The Lab Manual
:end-before: Table of Contents:
:::

## Units

::::{grid} 1 1 2 2

:::{card} [Molecular Cloning](/units/cloning/index.md)

- [Plasmids and Vectors](/units/cloning/plasmids-and-vectors.md)
- [Restriction/Ligation Cloning](/units/cloning/restriction-ligation.md)
- [Golden Gate Assembly](/units/cloning/golden-gate.md)
- [PCR](/units/cloning/pcr.md)
:::

:::{card} [Bacterial Cell Culture](/units/bacteria/index.md)

- [Culturing *E. coli*](/units/bacteria/culture.md)
- [Strain Selection](/units/bacteria/strain-selection.md)
- [Genetic Manipulation](/units/bacteria/genetic-manipulation.md)
:::

:::{card} [Mammalian Cell Culture](/units/mammalian-cells/index.md)

- [Growing Cells](/units/mammalian-cells/growing.md)
- [Maintaining Cells](/units/mammalian-cells/maintaining.md)
- [Storing Cells](/units/mammalian-cells/storing.md)
:::

:::{card} [Foundations](/units/foundations/index.md)

- [Aseptic Technique](/units/foundations/aseptic-technique.md)
:::

::::

:::{include} README.md
:start-at: I would love to have feedback
:::
