---
title: The Lab Manual
site:
  hide_outline: true
---

% README.md is also the GitHub landing page, so the two stay in sync by
% including it here. Two things differ on the site: README's "# The Lab Manual"
% heading is skipped, because this page's title already shows it, and its plain
% table of contents is replaced by the unit cards below. To do that, README is
% included in two pieces, cut at the text markers named below, with the cards
% in between. Editing either marker's wording in README will break this page,
% so change it here too. Keep the cards and README's list in step when a unit
% or chapter is added.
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
