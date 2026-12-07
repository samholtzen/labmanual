---
description: An introduction to plasmid DNA
---

# DNA, Plasmids, and Vectors

A plasmid is a circular piece of DNA, with no start or end. Circular DNA is very stable, since it has no free 5' or 3'-hydroxyl ends for {term}`nucleases <Nuclease>` to target {cite:p}`Dillingham_2008`. Plasmids were originally derived from bacteria, which harbor various kinds of plasmids encoding genes for reproduction, antibiotic resistance, and virulence {cite:p}`Rodriguez_Beltran_2021,Carattoli_2013`. Humans can take advantage of plasmids as a vector for genetic alteration or introduction of a perturbation to an organism. Plasmids can vary widely, but those used for routine gene expression contain the following: 

- {term}`Origin of replication`: the region of the plasmid that allows it to be propagated inside of a bacterium {cite:p}`del_Solar_1998`.

- {term}`Antibiotic resistance`: a selection marker. Cells carrying this gene grow in the presence of an antibiotic, thus showing which cells are carrying the plasmid we want. Cells that are untransformed (not carrying the plasmid) die {cite:p}`Cohen_1973`.

- {term}`Multiple cloning site (MCS)`: The site where (in traditional restriction/ligation cloning) the gene of interest can be inserted. The MCS is usually sandwiched between the promoter and the terminator {cite:p}`Yanisch_Perron_1985`.

- {term}`Promoter`: The region of the plasmid that recruits the transcription machinery in the target organism. Notably, this gene is not expressed in the bacterium.

- {term}`Terminator`: The region of the plasmid that signals the transcription machinery to stop synthesizing mRNA. Usually coupled with a {term}`poly-adenylation` (polyA) signal {cite:p}`Proudfoot_1976`.

Because a plasmid is circular and double stranded, the features encoded in this DNA have a pre-defined direction based on the biochemistry of transcription and replication. We read a sequence from 5' to 3', meaning the first base of the sequence is that which has a free 5', and the end base has a free 3'. An example of a plasmid is below, with the features marked in bold, the direction we read the feature as an arrow, and some examples of the sequences. Origins of replication and MCS are not usually annotated as having directionality.

A plasmid is a circular piece of DNA that contains genetic regions encoded in its nucleotide sequence. These are often called "feature" or "regions". A bare-bones mammalian expression plasmid usually has a {term}`promoter`, a {term}`multiple cloning site <Multiple cloning site (MCS)>`, a {term}`terminator`, an {term}`origin of replication`, and an {term}`antibiotic resistance gene <Antibiotic resistance>`. Since the MCS is not occupied by a gene of interest, we call this a {term}`vector`, a {term}`backbone`, or a {term}`parent plasmid`.

:::{figure} /media/plasmid.png
:label: fig-plasmid
:alt: A prototypical plasmid with regions like the MCS, antibiotic resistance marker, and origin of replication labeled.

A prototypical plasmid with common features annotated.
:::