# Temporal Pressure

Module: Temporal Pressure  
Framework Layer: Temporal Dynamics  
Primary Data Sources: Exposure features; O*NET Work Context  
Output Variable: temporal_pressure

---

# Definition

Temporal Pressure measures the expected speed at which artificial intelligence may be adopted within an occupation, based on the interaction between technological applicability and institutional constraints.

It captures how rapidly AI adoption may occur when occupational tasks are compatible with AI systems and when institutional conditions do not impose strong constraints on implementation.

The module integrates two core dimensions:

- Exposure, representing the technological applicability of AI to occupational tasks  
- Institutional Friction, representing constraints arising from error sensitivity, responsibility, and precision requirements  

Higher Temporal Pressure values indicate occupations where AI adoption is expected to occur more rapidly in practice.

Lower values indicate occupations where adoption is expected to be slower due to limited technological applicability, strong institutional constraints, or both.

---

# Conceptual Logic

Temporal Pressure represents the **adoption-speed dimension** of the AI Labor Tension Framework.

It captures the expected pace at which AI technologies may be implemented across occupations, conditional on both technological applicability and institutional constraints.

The module is structured around two interacting forces:

- **Exposure** as the enabling force, representing the extent to which occupational tasks are compatible with AI systems  
- **Institutional Friction** as the constraining force, representing the extent to which institutional conditions limit the speed of implementation  

This formulation reflects the distinction between **capability and adoption**.

Exposure is not reinterpreted as a measure of displacement, but as a condition of technological applicability that enables adoption speed.

An occupation may be highly exposed to AI without experiencing rapid adoption if institutional constraints are strong. Conversely, low institutional friction does not lead to rapid adoption in the absence of technological applicability.

Temporal Pressure therefore captures adoption dynamics as a conditional process:

AI adoption occurs rapidly only when both conditions are satisfied:
- tasks are compatible with AI (high Exposure)  
- institutional constraints are limited (low Institutional Friction)  

This ensures that the framework does not equate technological feasibility with realized adoption speed, and instead models adoption as the outcome of interacting enabling and constraining forces.

---

## Conceptual Scope — Adoption Speed vs Other Dimensions

Temporal Pressure captures only the **expected speed of AI adoption** across occupations.

It does not measure:

- the extent to which tasks can be substituted by AI  
- the degree to which AI complements human capabilities  
- labor market demand conditions or hiring dynamics  
- the economic magnitude of occupational disruption  
- realized adoption outcomes or observed diffusion of AI technologies  

These dimensions are modeled separately in other modules of the framework.

Temporal Pressure is specifically concerned with how quickly AI adoption may occur once it is technologically applicable, conditional on institutional constraints.

This distinction prevents the interpretation of technological capability as equivalent to rapid adoption, and separates the **feasibility of AI use** from the **pace at which it is implemented in practice**.

---

# Conceptual Structure

Temporal Pressure is composed of two core components:

- **Exposure**  
- **Institutional Friction**  

These components represent distinct but interacting dimensions of AI adoption dynamics.

Exposure captures the extent to which occupational tasks are technologically compatible with AI systems.

Institutional Friction captures the extent to which the occupational environment imposes constraints on implementation, particularly through error sensitivity, responsibility, and precision requirements.

These characteristics translate into slower adoption because they require validation, oversight, and accountability mechanisms before deployment.

The index is defined by the interaction between these two components.

Exposure operates as the enabling force, determining whether AI can be applied to occupational tasks.

Institutional Friction operates as the constraining force, determining whether AI can be implemented rapidly in practice.

This structure reflects a minimal representation of adoption dynamics, in which adoption speed depends jointly on technological applicability and institutional constraints, without requiring additional dimensions or parameters.


---

## Methodological Note — Institutional Friction Scope

Institutional Friction is not intended to measure formal regulation or legal constraints directly.

Instead, it captures institutional constraints in an operational sense, reflecting how error sensitivity, responsibility, and outcome dependence limit the speed at which AI systems can be implemented in practice.

Occupations with high consequences of error, strong impact on others, and high precision requirements tend to require stricter oversight, validation, and accountability, which act as effective constraints on rapid AI adoption.

As a result, Institutional Friction should be interpreted as a proxy for practical and organizational constraints on implementation, rather than as a direct measure of formal regulatory intensity.

---

## Exposure — Conceptual Role

Exposure represents the technological applicability of artificial intelligence to occupational tasks.

It captures the extent to which an occupation relies on tasks that are compatible with current AI capabilities and can be realistically performed by AI systems in practice.

Within Temporal Pressure, Exposure operates as the enabling force.

Higher Exposure increases the likelihood that AI adoption can occur rapidly, as the technical conditions for implementation are already present.

However, Exposure alone does not determine adoption speed, as implementation remains conditional on institutional constraints.

---

## Institutional Friction — Conceptual Role

Institutional Friction represents the extent to which occupational environments impose constraints on the speed of AI adoption.

Within Temporal Pressure, it operates as the constraining force, limiting how quickly AI systems can be implemented in practice.

Higher Institutional Friction reduces the expected speed of adoption, even in occupations where technological applicability is high.

---

# Variables

Temporal Pressure is constructed from two sets of variables:

## Exposure

Exposure is imported from the Exposure module as an occupation-level measure of technological applicability.

It captures the extent to which occupational tasks are compatible with current AI capabilities and can be realistically performed by AI systems in practice.

---

## Institutional Friction

Institutional Friction is constructed from selected O*NET Work Context variables:

- Consequence of Error  
- Health and Safety of Other Workers  
- Impact of Decisions on Co-workers or Company Results  
- Work Outcomes and Results of Other Workers  
- Importance of Being Exact or Accurate  

These variables capture key dimensions of occupational constraint:

- sensitivity to error  
- responsibility over outcomes  
- impact on other workers and organizational processes  
- requirement for precision and accuracy  

Together, they represent the degree to which an occupation is constrained by risk, accountability, and outcome dependence in its operational environment.

---

# Calculation Method

The Temporal Pressure index is computed in four sequential steps.

### Step 1 — Institutional Friction Construction

Selected O*NET Work Context variables are extracted at the occupation level.

Each variable is normalized using min-max scaling to ensure comparability across dimensions with different empirical ranges.

Institutional Friction is then computed as the mean of the normalized components.

---

## Methodological Note — Equal Weighting

Institutional Friction is constructed as the mean of its normalized components, assigning equal weight to each variable.

No differential weighting scheme is introduced, as there is no strong theoretical or empirical basis to justify prioritizing one dimension of constraint over another.

The selected variables capture complementary aspects of institutional constraint, including error sensitivity, responsibility, impact on others, and precision requirements.

Using equal weighting ensures transparency, interpretability, and robustness, avoiding the introduction of arbitrary parameterization that could distort the structure of the index.

The aggregation therefore reflects a balanced representation of institutional constraint as a multidimensional concept.

---

### Step 2 — Controlled Rescaling

The two final components used in the Temporal Pressure formulation are rescaled to bounded intermediate ranges:

- Exposure → [0.2, 0.9]  
- Institutional Friction → [0.2, 0.9]  

This produces:

- exposure_adj  
- friction_adj  

The rescaling is applied only at the final interaction stage.

---

## Methodological Note — Controlled Rescaling

A standard normalization to the [0,1] interval is not used, as values near the boundaries introduce mechanical distortions in a multiplicative formulation.

Values close to zero can collapse the index, while values close to one can eliminate the moderating effect of the constraint term.

To avoid these effects, both components are rescaled to intermediate ranges bounded away from extremes.

The admissible interval is defined as [0.2, 0.9], preserving a wide dynamic range while avoiding boundary saturation.

Within this interval:

- Exposure is rescaled to [0.2, 0.9]  
- Institutional Friction is rescaled to [0.2, 0.9]  

The objective of the rescaling is to ensure numerical stability and preserve meaningful variation in the multiplicative structure, without imposing a fixed absolute scale.

The interpretation of the index therefore relies on relative differences across occupations rather than absolute values.

---

### Step 3 — Final Interaction

Temporal Pressure is computed as:

Temporal Pressure =  
Exposure_adj × (1 − Institutional Friction_adj)

This formulation captures the joint effect of technological applicability and institutional constraint on the expected speed of AI adoption.

---

## Methodological Note — Functional Form

The Temporal Pressure index is defined using a multiplicative formulation:

Temporal Pressure =  
Exposure_adj × (1 − Institutional Friction_adj)

This structure reflects the interaction between an enabling condition and a constraining condition.

An additive formulation would treat Exposure and Institutional Friction as independent contributions. However, adoption speed emerges from their conditional relationship.

High technological applicability does not result in rapid adoption when institutional constraints are strong. Conversely, low institutional friction does not generate rapid adoption in the absence of technological applicability.

The multiplicative formulation ensures that:

- Exposure acts as the baseline enabling condition  
- Institutional Friction proportionally constrains the speed of adoption  

This produces a behavior in which adoption speed is jointly determined by both components, rather than by their independent contributions.

This formulation reflects a minimal structural assumption about adoption dynamics, avoiding the introduction of additional parameters or functional complexity beyond what is required to represent the interaction between enabling and constraining forces.

---

### Step 4 — Final Output

The final output stores:

- Exposure  
- exposure_adj  
- Institutional Friction  
- friction_adj  
- Temporal Pressure  

All variables are stored at the occupation level for downstream analysis and framework integration.

---

# Temporal Pressure Index

The Temporal Pressure index represents the expected speed of AI adoption across occupations.

It reflects the interaction between:

- the technological applicability of AI to occupational tasks (Exposure)  
- the extent to which institutional conditions constrain implementation (Institutional Friction)  

Higher values indicate occupations where AI adoption is expected to occur more rapidly, due to strong technological applicability and limited institutional constraints.

Lower values indicate occupations where adoption is expected to be slower, either because AI is less applicable to the task structure, because institutional constraints are strong, or both.

The index should be interpreted as a relative measure across occupations, rather than as an absolute prediction of adoption speed.

It captures differences in adoption dynamics within the structure defined by the framework and the underlying data.

---

# Data Sources

The Temporal Pressure module relies on two primary data sources:

- Exposure feature dataset  
- O*NET database  

The Exposure variable is imported from the Exposure module as an occupation-level measure of technological applicability.

Institutional Friction is constructed using O*NET Work Context variables, which provide standardized measures of occupational conditions related to error consequences, responsibility, and precision requirements.

All variables are mapped to the occupational level and integrated using standardized occupation codes.

---

## Methodological Note — Data Dependency

The Temporal Pressure index depends on O*NET task and work context definitions and reflects the structure of occupations within this framework.

Institutional Friction is derived from O*NET Work Context variables, which provide standardized measures of occupational conditions but do not directly capture formal regulation, organizational policies, or real-time institutional dynamics.

Exposure is imported from a separate module that is also based on O*NET task data.

As a result, the Temporal Pressure index reflects the structure and assumptions embedded in these data sources.

Results may vary under alternative task taxonomies, data definitions, or temporal updates to the underlying datasets.

---

# Implementation Procedure

The Temporal Pressure index is implemented through the following steps:

1. Load occupation-level Exposure scores from the Exposure module  
2. Extract selected O*NET Work Context variables related to institutional constraints  
3. Reshape Work Context data to one row per occupation  
4. Normalize selected variables using min-max scaling  
5. Aggregate normalized components to construct Institutional Friction  
6. Merge Exposure and Institutional Friction at the occupation level  
7. Apply controlled rescaling to both components  
8. Compute Temporal Pressure using the multiplicative formulation  
9. Store results for downstream analysis and framework integration  

---

# Output

The Temporal Pressure module produces an occupation-level index representing the expected speed of AI adoption.

The output dataset includes:

- Exposure  
- exposure_adj  
- Institutional Friction  
- friction_adj  
- Temporal Pressure  

Each variable is defined at the occupation level and is intended for use in downstream framework integration, comparative analysis, and visualization.

The index enables the identification of occupations where AI adoption is expected to occur more rapidly, as well as those where adoption is likely to be slower due to technological or institutional constraints.