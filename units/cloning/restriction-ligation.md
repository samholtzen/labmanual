---
description: An overview of restriction digests and ligation cloning.
---

# Restriction/Ligation Cloning

## Restriction Enzymes

{term}`Nucleases <Nuclease>` are a class of enzyme that acts to break down nucleic acids (DNA, RNA, etc). DNases (DNA nucleases), come in two flavors: exonuclease and endonucleases. Exonucleases, like their name suggests, act to digest DNA from its terminal 5'-OH or 3'-OH ends and are highly efficient at degrading DNA. In contrast, endonucleases cut DNA from inside and can be {term}`nonspecific` or cut only at a recognized sequence (restriction endonucleases) {cite:p}`Smith_1970`.

:::{figure} /media/restriction_enzymes.png
:label: fig-restriction-enzymes
:alt: the lineage of nuclease terminology

A visual description of nuclease terminology. Endo- and exonucleases describe the location of enzymatic action. 5' vs 3'-exonucleases describe the direction of digestion. Specific vs nonspecific endonucleases describe whether there is a preference in target sequence. Type II and type IIS describe whether the recognition site contains the cut site, or if the enzyme cuts upstream or downstream of its recognition site. 
:::

Type II and type IIS restriction enzymes are commonly used in molecular cloning due to their ability to recognize and cut at specific sequences of DNA {cite:p}`Roberts_2003`. Type II enzymes recognize palindromic sequences of DNA and cut, leaving either sticky (ends with single-stranded overhangs) or blunt (coherent base paired) ends {cite:p}`Kelly_1970,Pingoud_2001`. Type IIS enzymes recognize a specific sequence, but do not cleave it. Instead, they cut whatever sequence happens to be downstream, leaving sticky ends that can be any sequence {cite:p}`Szybalski_1991`.

Like everything in biology, restriction enzymes are not perfect. Oftentimes, there is a {term}`consensus` sequence where enzymes cut, but this sequence is not always strictly obeyed. Therefore, enzymes exhibit {term}`star activity`, or off-target cutting {cite:p}`Wei_2008`. An example of this is the restriction enzyme BamHI, where the most common cutting sequence is `G|GATCC` but depending on salt concentration and pH, it can cut at other sites {cite:p}`George_1982,Robinson_1995`.

## DNA Ligation

As you may have recognized, when using the correct restriction enzymes on both your backbone and your insert, you will have palindromic sequences that can base pair. This is the main reason we use Type II restriction enzymes: to guide assembly of two or more pieces of DNA based on their end homology. Restriction digests can give us these pieces of DNA, but we use DNA ligation to stitch them together.

The most common form of DNA ligase used in the lab is T4 DNA ligase, an enzyme that catalyzes the formation of a {term}`phosphodiester` bond between a 5'-phosphate and an adjacent 3'-OH group {cite:p}`Lehman_1974,Shuman_2009`. T4 ligase uses ATP to catalyze the reaction to join two DNA molecules with homology {cite:p}`Weiss_1967`.

:::{figure} /media/t4_ligase.png
:label: fig-t4-ligase
:alt: Ligation with T4 ligase, highlighting the requirement for phosphate groups, ATP, and the DNA ligase in the reaction.

The mechanism of DNA ligation with T4 ligase. Each fragment must possess a 5' phosphate and a free 3' hydroxyl group. DNA ligase binds and catalyzes the formation of a new phosphodiester bond between the 5' and 3' termini, requiring magnesium and ATP {cite:p}`Shi_2018`.
:::

## Protocols: Restriction Enzyme Cloning

1. [PCR Amplification of Insert](/protocols/pcr.md)
2. [Restriction Digest](/protocols/restriction-digest.md)
3. Gel extraction & cleanup
   - PCR and restriction digest cleanup: e.g. Zymo Research's [DNA Clean & Concentrate Kit](https://www.zymoresearch.com/products/dna-clean-concentrator-5)
   - Gel purification: e.g. NEB's [Monarch DNA Gel Extraction Kit](https://www.neb.com/en-us/products/t1020-monarch-dna-gel-extraction-kit)
4. [Ligation Reaction](/protocols/t4-ligase.md)
5. [Bacterial Transformation](/protocols/chemical-transformation-of-e-coli.md)
