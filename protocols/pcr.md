---
description: A protocol for setting up a generic PCR.
---


# Generic PCR Protocol

## Materials
- Template DNA
- Forward primer (10 µM working stock)
- Reverse primer (10 µM working stock)
- 2X Q5 PCR Mix 
- Nuclease-free water

% ## Time
%
% TODO. To fill a section in, delete the `% ` from the lines you want to keep,
% delete the rest, and the heading becomes a real one. The shape and fuller
% guidance are in protocols/template.md.
%
% For this protocol: note any point where it can be paused and picked up later.
%
% - **Hands-on:**
% - **Total:**
% - **Stopping point:**

% ## Safety
%
% TODO. To fill a section in, delete the `% ` from the lines you want to keep,
% delete the rest, and the heading becomes a real one. The shape and fuller
% guidance are in protocols/template.md.
%
% For this protocol: the Gel Green stain and the gel imaging system named under Verification, and how finished gels are disposed of.
%
% "None beyond standard lab PPE" is a legitimate answer. A pull request that
% changes this section gets extra review regardless of size.

## Protocol

### Standard 25 µL Reaction

| Component | Volume (µL) | Final Concentration |
|---|---|---|
| Nuclease-free water | 11.5 | — |
| Forward primer (10 µM) | 0.5 | 200 nM |
| Reverse primer (10 µM) | 0.5 | 200 nM |
| 2X Q5 PCR Mix | 12.5 | 0.5–1 U |
| Template DNA | 1.0 | 1–100 ng |
| **Total** | **25.0** | |

### Preparation Steps

1. Thaw all reagents and vortex briefly to mix.
2. Prepare a {term}`master mix` containing the PCR Mix and both amplification primers.
3. Aliquot master mix into individual PCR tubes.
4. Add template DNA to each tube.
5. Cap tubes and briefly centrifuge (1,000 × g, 5 seconds) to collect contents.

### Thermal Cycling Conditions

| Step | Temperature | Time | Cycles |
|---|---|---|---|
| Initial denaturation | 95 °C | 3 min | 1 |
| Denaturation | 95 °C | 30 sec |  |
| Annealing | 55–65 °C* | 30 sec | 25–35 |
| Extension | 72 °C | 1 min/kb |  |
| Final extension | 72 °C | 5–10 min | 1 |
| Hold | 4 °C | ∞ | — |

*Since Q5 has a higher salt concentration and a higher binding temperature than *Taq* polymerase, use an online calculator to determine the melting temperature of your primers and adjust accordingly. [This one](https://tmcalculator.neb.com/#!/main) on NEB's website is my favorite.

### Verification

1. Prepare a **1–2% agarose gel** in 1× TAE buffer with Gel Green stain (10,000X stock).
2. Load 5–10 µL of PCR product alongside a DNA ladder of appropriate size range.
    - We use the 1kb plus ladder from NEB, which has a size range of 100 - 10,000 bases
    - Depending on your yield, you might need to load much less than 5 µl.
3. Run gel at 100 V for 60 minutes.
4. Visualize on the gel imaging system.
5. Confirm a single band of the expected size.

% ## Expected result
%
% TODO. To fill a section in, delete the `% ` from the lines you want to keep,
% delete the rest, and the heading becomes a real one. The shape and fuller
% guidance are in protocols/template.md.
%
% For this protocol: the `### Verification` steps under Protocol already say how to check the result. Consider whether
% they belong here instead, as an expected result rather than a procedure. Either way, the size of
% the band a reader should be looking for is the piece that is missing.
%
% <What success looks like, concretely.>
%
% <The usual failure mode, and what it suggests.>
