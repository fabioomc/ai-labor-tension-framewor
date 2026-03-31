## Methodological Development Notes

## Task Displacement Pressure

### Initial specification

The module was initially defined as a multiplicative combination of Exposure and AI Integration Potential:

Task Displacement Pressure = Exposure ? (1 ? AI Integration Potential)

Both variables were assumed to be directly comparable and used without additional scaling adjustments.

---

### Identified issues

- Scale incompatibility between Exposure and AI Integration Potential:
  - variables were not bounded in a consistent range, leading to unstable multiplicative behavior
- Mechanical distortion due to raw scales:
  - values outside a controlled interval introduced numerical instability and invalid outputs
- Sensitivity to normalization:
  - direct normalization to a [0,1] range introduced boundary effects, collapsing the index near extremes
- Excessive dominance of AI Integration Potential:
  - high integration values could fully offset high exposure, suppressing displacement pressure even in highly exposed occupations
- Lack of structural hierarchy between components:
  - Exposure and Integration were treated symmetrically, failing to reflect Exposure as a necessary condition for displacement
- High structural correlation between Exposure and AI Integration Potential:
  - strong empirical correlation limited the effectiveness of parameter tuning to separate the indices

---

### Alternatives considered

- Direct multiplicative formulation using raw values.
- Full normalization of both variables to [0,1].
- Asymmetric normalization with different ranges for each variable.
- Additive difference-based formulation.
- Smoothed multiplicative variants with dampened integration effect.
- Adjustment of conceptual weights in both modules.
- Increased penalization of physical and human intensity components.
- Interaction-based formulations introducing conditional dependence between variables.

---

### Final specification

Task Displacement Pressure is computed as:

Task Displacement Pressure =
Exposure_adj ? (1 ? ? ? AI Integration Potential_adj ? Exposure_adj)

Where:

- Exposure_adj and AI Integration Potential_adj are rescaled to the range [0.2, 0.9]
- ? is a scaling parameter controlling the strength of the moderating effect of integration (? = 0.75)

The formulation introduces a conditional interaction between Exposure and AI Integration Potential.

---

### Rationale

- Controlled rescaling ensures numerical stability and avoids boundary distortions in the multiplicative structure.
- The interaction term (AI Integration Potential ? Exposure) introduces a hierarchical relationship:
  - Exposure defines the baseline level of substitution potential
  - AI Integration Potential acts as a conditional moderator, activated proportionally to exposure
- The inclusion of ? prevents integration from fully offsetting substitution in highly exposed occupations, preserving meaningful displacement pressure.
- This formulation resolves the limitation of the original specification, where high integration could dominate the index.
- Empirical testing showed that correlation between Exposure and Integration is structural, not parametric, and should not be artificially removed.

---

### Impact on results

- Eliminated boundary-related distortions and ensured numerical stability.
- Reduced excessive dominance of AI Integration Potential.
- Preserved the structural role of Exposure as the primary driver of displacement.
- Introduced meaningful variation driven by integration through conditional interaction.
- Improved ranking behavior in edge cases, especially high exposure and high integration occupations.
- Produced more theoretically consistent and interpretable occupational rankings.

---

### Notes

- The strong empirical correlation between Exposure and AI Integration Potential reflects underlying task structure in occupational data rather than a modeling artifact.
- The final specification accepts this structural relationship and focuses on modeling their interaction rather than enforcing artificial separation.

---
