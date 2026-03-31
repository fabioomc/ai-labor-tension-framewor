## Methodological Development Notes

## Economic Stakes

### Initial specification

The module was initially defined to measure the economic importance of occupations using two variables:

- employment size
- median wage

These variables were combined using equal weights after normalization:

Economic Stakes =
0.5 ? Employment
+
0.5 ? Wage

---

### Identified issues

- Large variation in employment scale across occupations introduced potential dominance of high-employment occupations.
- Wage distribution exhibited long-tail behavior, raising concerns about potential overrepresentation of high-wage occupations.
- Uncertainty regarding whether equal weighting adequately reflected aggregate economic impact.

---

### Alternatives considered

- Using raw employment without transformation.
- Applying logarithmic transformation to both employment and wage.
- Adjusting weights to favor employment over wage.
- Constructing a multiplicative formulation (employment ? wage) as a proxy for total wage bill.

---

### Final specification

The module is computed using:

- log-transformed employment
- raw median wage

Both variables are normalized using Min?Max scaling and combined with equal weights:

Economic Stakes =
0.5 ? normalized log(employment)
+
0.5 ? normalized median wage

---

### Rationale

- Log transformation of employment reduces extreme scale differences while preserving rank ordering.
- Normalization ensures comparability between employment and wage dimensions.
- Equal weighting preserves conceptual symmetry between labor market scale and economic value per worker.
- Avoiding log transformation on wage maintains interpretability of wage differences.

---

### Impact on results

- The index captures both large-scale occupations and high-wage occupations without dominance from either dimension.
- Extreme employment values no longer mechanically determine rankings.
- High-wage, low-employment occupations do not disproportionately dominate top ranks.
- The resulting distribution is stable and interpretable as a measure of aggregate economic magnitude.

---

### Notes

- Correlation analysis confirms balanced contributions from employment and wage components.
- The specification aligns with the objective of measuring aggregate economic impact rather than occupational size alone.

---
