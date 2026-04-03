## Methodological Development Notes

## Temporal Pressure

### Initial specification

The module was initially defined as a multiplicative interaction between Exposure and Institutional Friction:

Temporal Pressure =
Exposure ? (1 ? Institutional Friction)

Both variables were used directly in their constructed forms without additional scaling adjustments.

---

### Identified issues

- Scale incompatibility between Exposure and Institutional Friction
  - Although both variables were bounded, their empirical distributions differed, leading to disproportionate influence in the multiplicative interaction

- Sensitivity to boundary values
  - Values close to 0 or 1 introduced mechanical distortions, either collapsing the index or overly dampening variation

- Potential imbalance in interaction
  - Without controlled scaling, one component could dominate the index, reducing the intended joint interpretation

---

### Alternatives considered

- Direct multiplicative formulation using raw values
- Standard normalization of both variables to the [0,1] range
- Introduction of weighting parameters to control the relative influence of Exposure and Institutional Friction
- More complex interaction structures, similar to those used in Task Displacement Pressure

---

### Final specification

The final formulation maintains a simple multiplicative structure with controlled rescaling:

Temporal Pressure =
Exposure_adj ? (1 ? Institutional Friction_adj)

Where:

- Exposure_adj ? [0.2, 0.9]
- Institutional Friction_adj ? [0.2, 0.9]

Both variables are rescaled from their original distributions into bounded intermediate ranges prior to computation.

---

### Rationale

- Controlled rescaling ensures comparability between components without imposing strict normalization to boundary values.
- Avoiding the [0,1] extremes prevents mechanical collapse of the multiplicative term and preserves variation across occupations.
- The multiplicative structure reflects the conceptual interaction between:
  - Exposure as an accelerating force
  - Institutional Friction as a constraining force
- Unlike complementarity-based interactions, Institutional Friction operates as a direct limiter, making additional parameters or higher-order interactions unnecessary.

---

### Impact on results

- The resulting distribution is stable and avoids saturation effects.
- Occupations with low Exposure consistently exhibit low Temporal Pressure, regardless of Institutional Friction.
- Occupations with high Institutional Friction remain concentrated at the lower end of the distribution, even when Exposure is high.
- The index preserves meaningful differentiation across occupations while maintaining interpretability.

---

### Notes

- The rescaling is applied only at the final stage of the model to ensure stability in the interaction, while preserving the internal construction logic of each component.
- Institutional Friction is interpreted as a practical implementation constraint rather than a direct measure of formal regulation.

---
