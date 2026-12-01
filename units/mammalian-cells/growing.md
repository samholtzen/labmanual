---
description: A guide on growing mammalian cells in culture.
---

# Growing mammalian cells

Revisiting the ecological metaphor for cell culture I referenced in the section on [bacteria](/units/bacteria/culture.md#the-bacterial-culture-life-cycle), mammalian cell growth follows a similar model. In a growth vessel, adherent cells will use nutrients to divide and (for the most part) will continue to consume nutrients and divide until the population reaches carrying capacity. The carrying capacity of the growth vessel is defined not only by available nutrients, but also growth surface area and the accumulation of toxic metabolites. Population dynamics aside, these attributes of mammalian cell culture represent a handful of practical guidelines for the day-to-day maintenance of mammalian cell lines:

1. Cells like neighbors, but not too many.
2. Cells need plenty of nutrients.
3. Cells need a clean environment.

## Growth format

Mammalian cells in culture are either {term}`adherent` or in {term}`suspension`, which determines the vessel we use to grow them. Adherent cells *adhere* to a surface in a monolayer and require anchoring to grow. Examples of these types of cells are epithelial cells or fibroblasts, where extensive {term}`extracellular matrix` provides a scaffold for growth. In contrast, suspension cells are grown *free-floating* in media. Examples of these are cultured white blood cells or HeLa cells that have been trained to grow in suspension. By yield, suspension cells are preferable since they are only limited to the volume of the flask {cite:p}`Merten_2015`. Adherent cells, however, are the most common since many techniques like microscopy require a monolayer.

Most cells experience a type of negative feedback called {term}`contact inhibition` {cite:p}`Abercrombie_1954,Eagle_1967`. During normal growth and development, cell crowding cues adjacent cells to arrest their growth, mediated by mechanical and biochemical forces {cite:p}`Zhao_2007,Dupont_2011`. Crowding in a cell culture dish changes the phenotype of the cell line from exponential growth to a state akin to stationary phase in bacteria. Immortalized cell lines experience contact inhibition to a lesser extent than others, but will still undergo phenotypic changes upon overcrowding {cite:p}`Abercrombie_1979`.

## Growth media

There are as many media formulations as there are mammalian cells, but by far the most used media is DMEM (Dulbecco's Modified Eagle Medium), whose formulation is itself derived from Basal Medium Eagle (BME) {cite:p}`Dulbecco_1959,Eagle_1955,Eagle_1959`. Base DMEM contains the following {cite:p}`Yao_2017`:

- {term}`Amino acids`
  - All amino acids except aspartate, glutamate, asparagine, proline, and alanine.
- {term}`Vitamins`
  - Choline, pantothenic acid, folic acid, niacinamide, pyridoxine, riboflavin, thiamine, inositol
- {term}`Inorganic salts`
  - Sodium, magnesium, calcium, iron, chloride, bicarbonate, phosphate, sulfate, potassium
- {term}`Glucose`
- {term}`A pH indicator <pH indicator>` (typically phenol red) {cite:p}`Berthois_1986`

Cells are never cultured in base DMEM. Instead, DMEM is supplemented with fetal bovine serum (FBS), which contains additional nutrients and growth factors that are required for cells to grow {cite:p}`van_der_Valk_2018`. Some formulations also require the addition of glutamine in the form of glutamine-alanine dipeptide and sodium pyruvate as an alternate energy source. An antibiotic penicillin/streptomycin is usually included to prevent accidental bacterial growth. This is what is referred to as {term}`complete media`.

## pH

Mammalian extracellular pH is precisely controlled at around 7.4, meaning that growth media should also match this precisely. Any changes in pH can cause cells to die very quickly. As such a {term}`buffer` is used to maintain media pH in response to increases or decreases in species that would otherwise alter the pH. The most common pH buffering system is the {term}`bicarbonate buffering system`, which uses dissolved sodium bicarbonate in equilibrium with atmospheric $CO_{2}$ in the following equations {cite:p}`Michl_2019`:

$$
CO_{2}(g) \leftrightarrow CO_{2}(aq) + 2H_{2}O \leftrightarrow H_{3}O^{+} + HCO_{3}^{-}
$$

As pH decreases and the solution becomes more acidic, the sodium bicarbonate and hydronium ion forms carbon dioxide and water. The water remains, but the $CO_2$ leaves into the atmosphere. To maintain the pH at 7.4, cells are kept under an atmosphere of 5% $CO_2$, much higher than the 0.04% in room air. Most cell culture media uses the bicarbonate buffer system, but others use a combination of bicarbonate and other organic acids such as MOPS or HEPES (part of a larger class called {term}`Good's Buffers`) {cite:p}`Good_1966`.
