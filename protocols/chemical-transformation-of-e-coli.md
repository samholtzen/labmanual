---
description: A protocol for chemically transforming E. coli.
---

# Chemical transformation of E. coli

Adapted from NEB’s “High Efficiency Transformation Protocol” and “5 Minute Transformation Protocol”

## Materials

- NEB 5-alpha
- Heat block
- Ice
- Ice bucket
- SOC
- Plates

## Time

- **Hands-on:**: 5 minutes
- **Total:** 15 minutes
- **Stopping point:** None

## Safety

In addition to routine lab PPE, be cautious of Bunsen burner flames during the plating and transformation.

## Protocol

1. Thaw a tube of NEB 5-alpha Competent *E. coli* cells on ice until the last ice crystals disappear. Mix gently and carefully pipette 50 µL of cells into a transformation tube on ice.
2. Add 1–5 µL containing 1 pg–100 ng of plasmid DNA to the cell mixture. Carefully flick the tube 4–5 times to mix cells and DNA. **Do not vortex.**
3. Place the mixture on ice for 5 minutes. Do not mix.
4. Heat shock at exactly 42 °C for exactly 30 seconds. Do not mix. {cite:p}`Mandel_1970,Cohen_1972`
5. Place on ice for 5 minutes. Do not mix.
6. Pipette 950 µL of room temperature SOC into the mixture. {cite:p}`Hanahan_1983`
7. Place at 37 °C for 60 minutes. Shake vigorously (250 rpm).
8. Warm selection plates to 37 °C.
9. Mix the cells thoroughly by flicking the tube and inverting.
10. Spread 50 µL of recovery mixture onto a selection plate and incubate at 37 °C overnight. Alternatively, at 30 °C for 36 hours or room temperature over the weekend.
11. Keep the rest of the recovery mixture in the fridge for plating if all did not go well.

## Expected result

The metrics for judging whether a transformation went well is transformation efficiency. This simply means of the possible colony forming units (CFUs) in a tube of *E. coli*, how many were successfully transformed? Generally, 50 µL of a chemical transformation of *E. coli* can yield $1-3\times10^9$ CFU per microgram of input DNA. A successful transformation looks like a few dozen colonies on a plate. Depending on the efficiency of the reaction and how much assembled plasmid goes into the reaction, 5–100 colonies is considered successful.

There are a couple of failure modes you will see on an unsuccessful transformation:

1. **A lawn**: One tube of competent *E. coli* cells has enough bacteria to form a "lawn", or a completely confluent plate where individual colonies are not distinguishable from each other. This often means that you either forgot to add the antibiotic selection to your plate, your strain of *E. coli* was already resistant to your antibiotic, or you transformed a much higher amount of DNA than was called for in the protocol.
2. **No colonies**: This gets a bit tricky. If you get a negative result, you won't know what happened unless you ran a positive control alongside your assembly. Many chemically competent cells ship with a pUC19 plasmid {cite:p}`Yanisch_Perron_1985`, which can be transformed alongside your assembly transformation to rule out any issues with the transformation itself.
