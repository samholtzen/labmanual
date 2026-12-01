---
description: A protocol for setting up a generic restriction digest.
---

# Restriction Digest

## Materials

- Plasmid or linear DNA
- Restriction enzyme
- Compatible restriction enzyme buffer (usually rCutSmart)
- Nuclease-free water

## Time

- **Hands-on:** 10 minutes
- **Total:** 25–70 minutes
- **Stopping point:** after digest is finished, it can be stored at -20 °C for up to a week.

## Safety

None beyond standard lab PPE (gloves, closed-toed shoes, long pants, hair half back).

## Protocol

1. If you are digesting DNA with more than one restriction enzyme, ensure that your buffer is compatible with both using [this chart](https://www.neb.com/en-us/tools-and-resources/usage-guidelines/nebuffer-performance-chart-with-restriction-enzymes?srsltid=AfmBOoohQHuFfPyOZgvVAL2z5X4xYZN3m95GNQnkzz7IdvLLxeSvnJ3t) from NEB. In addition, ensure that the enzymes are both active at the same incubation temperature.
2. Thaw both the restriction enzyme(s) and buffer on ice.
3. Add 1–2 µg of the plasmid or linear DNA to be digested to PCR tubes.
4. Add the following reagents to the tube that contains the DNA:

    | Component | Volume (µL) | Final Concentration |
    |---|---|---|
    | Digest buffer (10X) | 5 | - |
    | Nuclease-free water | to 49 | — |
    | Restriction enzyme(s) | 1 | 10 U |
    | **Total volume** | **50** | |

5. Load the PCR tubes into a thermocycler and set to the incubation temperature found in the chart in step 1.
6. Incubate the digest for 15–60 minutes.

    :::{note}
    Incubation times vary widely between enzymes. When in doubt, check the manufacturer's documentation.
    :::

7. ***Optional***: Heat inactivate the restriction enzymes with a 5 minute incubation at 60 °C. Some enzymes, like BamHI, cannot be heat inactivated.
8. Store at -20 °C or continue to gel electrophoresis for purification or visualization.

## Expected result

To check whether your restriction digest was successful, you will normally run an agarose gel to separate and visualize your fragments. This can give you some feedback around the extent of your digestion or any off-target cutting. When running a check gel, you will want to run an undigested control for comparison. A successful digestion shows bands at your expected band sizes and very little to no undigested plasmid.

There are a couple of failure modes you will see on an unsuccessful gel:

1. **One band that lines up with your undigested control**: this indicates your digestion did not run efficiently. Double check your buffer or enzyme to make sure they're not expired.
2. **Multiple bands at unexpected sizes**: this indicates {term}`star activity`, where your enzyme is cutting at sequences similar to but not exactly its cognate recognition site. Try changing the salt concentration or buying a new restriction enzyme that has been modified to reduce star activity {cite:p}`Polisky_1975,Wei_2008`.
3. **Smeared, unresolved bands**: this indicates some level of DNase contamination, or a poor gel environment. Try starting fresh with new water and buffer.
