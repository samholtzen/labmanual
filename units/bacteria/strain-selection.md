---
description: An article describing different strains of E. coli and their uses.
---

# *E. coli* strain selection

The diversity of *E. coli* strains, like the diversity of bacteria writ large, is immense and a bit daunting. That said, for most applications, you will be using one or two strains of *E. coli* for your daily work. Below are two molecular biology techniques and the bacteria they use: cloning and protein expression.

## Cloning

Since DNA encodes the instructions of life, manipulating and altering DNA sequences is the first step to engineering biology. To do this, we undertake [molecular cloning](/units/cloning/index.md), a process by which we shuffle, cut, paste, edit, and delete sequences in a molecule of DNA. *In vitro*, we can edit DNA sequences very efficiently, but the yields of fully-formed plasmid DNA are inadequate for most *in vivo* applications. Instead, we use bacteria to synthesize and propagate plasmid DNA to improve our yield.

An ideal host bacterium has the following attributes: (i) it is easily transformed with a plasmid of interest, (ii) it grows quickly at close to ambient temperatures, (iii) it is not pathogenic, and (iv) its growth media is cheap and readily accessible {cite:p}`Blount_2015`. Our friend *E. coli* meets all of these criteria. Extensive engineering has gone into developing strains of the bacteria that are more amenable to hosting and replicating plasmids than their wild-type counterparts.

Wild-type *E. coli* contains several genes that make it natively inhospitable to harboring and replicating plasmids effectively. Two of the genes that reduce plasmid yield are *recA* (a recombinase that natively fixes DNA damage, but can lead to plasmid multimerization) {cite:p}`Clark_1965,Cox_2007,Vaisbourd_2025` and *endA* (an endonuclease that degrades DNA in the periplasm before it can be transformed) {cite:p}`Wright_1971,Jekel_1994`. Inactivating point mutations of these genes increases plasmid yields, as more cells retain the plasmid and can therefore propagate it {cite:p}`Taylor_1993`. Deleting these two genes yields the strain {term}`DH5α`, the most common *E. coli* strain used for cloning {cite:p}`Hanahan_1983,Anton_2016`.
