# Task Displacement Pressure

## Framework Layer

Derived Metric  
(Task Layer Integration)

---

## Data Sources

- Exposure (O*NET Work Activities)  
- AI Integration Potential (O*NET Work Activities)  

---

## Output Variable

task_displacement_pressure ∈ ℝ⁺  

---

## Definition

Task Displacement Pressure measures the relative intensity of AI-driven substitution pressure within an occupation.

It captures the interaction between the extent to which tasks can be performed by AI systems and the extent to which those tasks can be augmented by AI in a complementary role.

The metric reflects how strongly AI capabilities translate into potential task displacement rather than task enhancement.

---

## Conceptual Logic

Task Displacement Pressure emerges from the interaction between two distinct dimensions of AI impact:

- **Exposure** → the degree to which occupational tasks can be performed by AI systems  
- **AI Integration Potential** → the degree to which AI can complement and enhance human task execution  

These dimensions represent fundamentally different mechanisms:

- Exposure reflects **substitution capability**  
- AI Integration Potential reflects **complementarity capability**  

Displacement pressure arises when substitution potential exceeds complementarity.

This relationship is not additive. Instead, complementarity moderates the effective impact of substitution.

As a result, Task Displacement Pressure is defined as a function of:

- the intensity of substitutable task content  
- attenuated by the capacity for AI-human integration  

This formulation ensures that occupations with similar exposure levels may exhibit different displacement dynamics depending on their integration potential.

The metric therefore captures not only the presence of AI-compatible tasks, but the balance between substitution and augmentation within the task structure of each occupation.

---

## Conceptual Scope

Task Displacement Pressure captures the interaction between AI substitution capability and AI complementarity at the occupational level.

It measures the relative intensity of displacement pressure arising from the task structure of occupations.

The metric does not capture:

- labor market demand  
- institutional constraints  
- adoption dynamics  

These dimensions are addressed in other layers of the framework.

---

## Conceptual Structure

Task Displacement Pressure is defined as the interaction between two core components:

- Exposure (substitution capability)  
- AI Integration Potential (complementarity capability)  

These components operate asymmetrically.

Exposure represents the extent to which tasks can be performed by AI systems.

AI Integration Potential represents the extent to which AI enhances rather than replaces human task execution.

The relationship between these components is not additive.

Instead, complementarity moderates the effective impact of substitution.

As a result, displacement pressure emerges when:

- substitutable task content is high  
- and the capacity for AI-human integration is limited  

This structure allows occupations with similar exposure levels to exhibit different displacement dynamics depending on their integration potential.

---

## Conceptual Rationale

Substitution and complementarity represent distinct mechanisms of technological impact.

Tasks that are technically automatable do not necessarily lead to displacement if AI can be effectively integrated into human workflows.

Conversely, tasks with limited integration potential are more likely to experience displacement pressure when exposure is high.

A multiplicative interaction between these components reflects this asymmetry.

Exposure defines the baseline intensity of substitution capability, while AI Integration Potential attenuates this effect.

This formulation ensures that displacement pressure is driven by the balance between substitution and augmentation rather than by either dimension in isolation.

---

## Calculation Method

Task Displacement Pressure is computed as a multiplicative interaction between Exposure and AI Integration Potential.

### Step 1 — Input Variables

For each occupation:

- Exposure is obtained from the Exposure module  
- AI Integration Potential is obtained from the AI Integration Potential module  

Both variables are defined at the occupation level and reflect distinct dimensions of AI impact.

---

### Step 2 — Controlled Rescaling

Both variables are rescaled to controlled intermediate ranges:

- Exposure → rescaled to the range [0.2, 0.9]  
- AI Integration Potential → rescaled to the range [0.2, 0.9]  

This produces:

- Exposure_adj  
- AI Integration Potential_adj  

---
## Methodological Note — Controlled Rescaling

A standard normalization to the [0,1] interval is not used, as values near 0 or 1 introduce mechanical distortions in a multiplicative formulation.

Values close to zero can collapse the index, while values close to one can eliminate the moderating effect of the complement term.

To avoid these effects, both variables are rescaled to intermediate ranges bounded away from extremes.

The admissible interval is defined as [0.2, 0.9], preserving a wide dynamic range while avoiding boundary saturation.

Within this interval:

- Exposure is rescaled to [0.2, 0.9]  
- AI Integration Potential is rescaled to [0.2, 0.9]  

The objective of the rescaling is to ensure numerical stability and preserve meaningful variation in the multiplicative structure, without imposing a fixed absolute scale.

The interpretation of the metric therefore relies on relative differences across occupations rather than absolute values.

---

## Methodological Note — Robustness

Sensitivity tests on alternative rescaling ranges confirm that results are stable and rankings are preserved. See analysis notebooks for details.

---

### Step 3 — Complement Transformation

The moderating effect of AI Integration Potential is introduced through a conditional complement transformation:

1 − α × AI Integration Potential_adj × Exposure_adj  

This formulation ensures that the impact of integration is conditional on the level of exposure.

Integration acts as a moderating factor only when substitution potential is present, rather than as an independent offset.
---

## Methodological Note — Complement Structure

The complement transformation reflects the role of integration as a mitigating factor that operates conditionally on exposure.

Higher integration potential reduces the effective impact of substitution, but only when substitutable task content is present.

This ensures that:

- low exposure → low displacement pressure regardless of integration  
- high integration → reduces, but does not eliminate, displacement pressure when exposure is high  

The complement structure encodes the asymmetry between substitution and augmentation, while preserving the structural role of exposure as the primary driver of displacement pressure.

---

### Step 4 — Final Aggregation

Task Displacement Pressure is computed as:

Task Displacement Pressure =  
Exposure_adj × (1 − α × AI Integration Potential_adj × Exposure_adj)

where α ∈ (0,1) controls the strength of the moderating effect of AI Integration Potential.

---

## Methodological Note — Multiplicative Interaction

The use of a multiplicative formulation reflects the interaction between substitution and complementarity.

An additive formulation would treat these dimensions as independent contributions. However, displacement pressure emerges from their conditional relationship.

High substitution capability does not necessarily result in displacement if integration potential is also high. At the same time, integration does not fully offset substitution when exposure is high.

The formulation is defined as:

Task Displacement Pressure =  
Exposure_adj × (1 − α × AI Integration Potential_adj × Exposure_adj)

The presence of Exposure in both terms reflects two distinct roles.

The first term captures the baseline level of substitution potential.

The second term scales the moderating effect of AI Integration Potential by the level of exposure.

This ensures that integration only attenuates displacement pressure proportionally to the amount of substitutable task content.

As a result, integration does not act as an independent offset, but as a conditional moderator activated by exposure.

A scaling parameter α is introduced to control the strength of the moderating effect of AI Integration Potential.

An intermediate value (α = 0.75) is selected based on sensitivity analysis, balancing two conditions:

- preserving the structural role of exposure as the primary driver of displacement  
- allowing integration to meaningfully influence the ranking of occupations  

This specification reflects the assumption that complementarity operates as a partial, rather than dominant, mitigating force in the presence of high substitution potential.

---

## Methodological Note — Structural Correlation

Exposure and AI Integration Potential exhibit strong empirical correlation due to shared underlying task structure.

Multiple adjustments were evaluated, including:

- alternative normalization schemes  
- increased penalization of physical and human task components  
- modification of conceptual weights  

These adjustments did not materially reduce correlation.

This indicates that the observed relationship reflects structural properties of occupational task composition rather than a modeling artifact.

As a result, the final specification preserves both dimensions without enforcing artificial separation.

---

## Task Displacement Pressure Index

The Task Displacement Pressure index provides an occupation-level measure of the intensity of AI-driven substitution pressure.

The index reflects the interaction between:

- the extent to which tasks can be performed by AI systems  
- the extent to which those tasks can be complemented by AI  

As a result, the index captures the balance between substitution and augmentation within the task structure of occupations.

High values indicate occupations where:

- task content is highly exposed to AI capabilities  
- and the potential for AI-human complementarity is limited  

These occupations are more likely to experience structural displacement pressure.

Low values indicate occupations where:

- exposure to AI-capable tasks is limited  
- or AI can be effectively integrated into human workflows  

In these cases, AI is more likely to augment rather than replace human work.

The index therefore distinguishes between:

- occupations where AI acts primarily as a substitute  
- occupations where AI acts primarily as a complement  

This distinction allows for a more precise characterization of technological impact than exposure alone.

---

## Data Sources

Task Displacement Pressure is constructed using outputs from two previously defined modules:

- Exposure (O*NET Work Activities)  
- AI Integration Potential (O*NET Work Activities)  

Both inputs are derived from O*NET Importance scores (IM) and are computed at the occupation level.

Exposure captures the extent to which occupational tasks can be performed by AI systems.

AI Integration Potential captures the extent to which AI can complement and enhance human task execution.

The Task Displacement Pressure index does not introduce additional raw data sources. Instead, it integrates these precomputed dimensions into a single derived metric.

---

## Methodological Note — Data Dependency

The metric inherits the data structure of its underlying components, which are based on O*NET task definitions. Results may vary under alternative task taxonomies or data sources.

---

## Implementation Procedure

1. Load Exposure and AI Integration Potential datasets  
2. Align both variables at the occupation level using SOC codes  
3. Rescale Exposure and AI Integration Potential to controlled intermediate ranges, producing Exposure_adj and AI Integration Potential_adj  
4. Compute the complement of AI Integration Potential as:

  1 − α × AI Integration Potential_adj × Exposure_adj

5. Compute Task Displacement Pressure as:

   Exposure_adj × (1 − α × AI Integration Potential_adj × Exposure_adj)

6. Assemble the final dataset including both original and adjusted variables  
7. Export the dataset for downstream framework integration and analysis   

---

## Output

The final dataset is stored as:

data/interim/features/task_displacement_pressure_features.csv  

The dataset contains the following variables:

- soc_code  
- occupation_title  
- Exposure  
- AI Integration Potential  
- Exposure_adj  
- AI Integration Potential_adj  
- task_displacement_pressure  

This dataset is used in downstream framework integration and analysis layers.