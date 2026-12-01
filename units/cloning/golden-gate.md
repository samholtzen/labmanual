---
description: An article describing the Golden Gate cloning procedure.
---

# Golden Gate Assembly

Traditional {term}`restriction/ligation` cloning using type II enzymes and a T4 ligase is useful for joining one or two inserts into vector. This requires *multiple* restriction enzymes, each with a different recognition sequence. Since the pool of palindromic sequences between 4 and 8 nucleotides in length is limited {cite:p}`Pingoud_2001`, increasing the number of inserts becomes very difficult. This is why we turn to type IIS restriction enzymes for multi-insert cloning {cite:p}`Szybalski_1991`.

Recall in the section on [restriction enzymes](/units/cloning/restriction-ligation.md#restriction-enzymes), type IIS restriction enzymes do not cut at their cognate recognition sequence, but instead cut asymmetrically. This leaves a sticky-end of *any* nucleotide sequence `NNNN`. If designed correctly, the sequences of overhanging DNA in each of your fragments will complement with each other, allowing for {term}`annealing` and subsequent ligation with T4 ligase. This technique was originally published in 2008, under the name [Golden Gate](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0003647) {cite:p}`Engler_2008`.

Although it requires some very precise design, one can design a vector that has a self-excising type IIS restriction site that matches directly with the overhangs left from the type IIS site on the fragments you want to insert. Since the overhangs can be any sequence of `NNNN`, one can theoretically ligate up to 120 fragments simultaneously in one reaction {cite:p}`Pryor_2020`. In reality, though, Golden Gate is rarely used to ligate more than 13-35 fragments due to mismatches during annealing {cite:p}`Potapov_2018,Potapov_2018b,Engler_2009,Weber_2011`.

:::{figure} /media/golden_gate.png
:label: fig-golden-gate
:alt: Golden gate cloning, with a description of destroyed restriction enzyme sites and a scarless assembly.

Golden Gate cloning
:::

## Protocol: Golden Gate Assembly

1. [One-Pot Assembly Reaction](/protocols/golden-gate.md)
2. [Bacterial Transformation](/protocols/chemical-transformation-of-e-coli.md)
