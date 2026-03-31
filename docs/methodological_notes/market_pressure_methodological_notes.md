## Methodological Development Notes

## Market Pressure

### Initial specification

The module was initially defined as a measure of labor market demand using:

- projected employment growth
- annual occupational openings

The index combined both variables using fixed weights after normalization.

---

### Identified issues

- Annual openings in absolute terms were strongly influenced by occupation size, causing large occupations to dominate the index.
- The formulation did not clearly separate demand intensity from employment scale.
- Conceptual ambiguity emerged regarding whether the module should measure pure labor demand or labor market tightness (demand-supply imbalance).

---

### Alternatives considered

- Retaining annual openings in absolute form.
- Constructing a labor market tightness measure incorporating supply-side variables.
- Applying alternative weighting schemes between growth and openings.

---

### Final specification

Market Pressure is defined as a measure of labor demand dynamics based on:

- projected employment growth (direction of demand)
- occupational openings rate (intensity of demand)

The openings rate is defined as:

annual_openings / employment_current

Both variables are normalized and combined as:

Market Pressure =
0.5 ? Projected Employment Growth
+
0.5 ? Occupational Openings Rate

---

### Rationale

- Transforming annual openings into an openings rate removes scale bias and allows the index to capture hiring intensity relative to occupation size.
- Using projected growth and openings rate jointly captures two complementary dimensions:
  - structural demand trajectory
  - current hiring pressure
- Restricting the measure to demand, excluding supply, preserves conceptual separation from Entry Barrier, which captures supply-side frictions.
- Equal weighting ensures balanced contribution of both dimensions without introducing additional assumptions.

---

### Impact on results

- Eliminated dominance of large occupations in the index.
- Improved comparability across occupations of different sizes.
- Produced rankings consistent with known patterns of expanding and declining occupations.
- Enhanced interpretability as a pure labor demand measure.

---

### Notes

- The module captures demand-side labor market dynamics and does not incorporate supply constraints or labor market tightness by design.
- Empirical analysis indicates that openings rates are often the dominant driver of variation, even under equal weighting.

---
