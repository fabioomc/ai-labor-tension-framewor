## Methodological Development Notes

## Entry Barrier

### Initial specification

The Entry Barrier module was initially defined as a measure of occupational entry difficulty based on structural requirements.

It was conceptualized using:

- O*NET Job Zone as a proxy for preparation requirements
- occupational licensing as a proxy for institutional restrictions

The index combined these components into a single measure of entry difficulty.

---

### Identified issues

- Job Zone was identified as an aggregated and coarse proxy, lacking transparency and granularity.
- Conceptual ambiguity emerged between entry difficulty and resistance to AI adoption.
- Potential overlap existed with institutional constraints captured in other framework dimensions.
- The original formulation offered limited ability to decompose the sources of occupational rigidity.

---

### Alternatives considered

- Retaining Job Zone as the sole proxy for human capital requirements.
- Expanding human capital into separate components (education, experience, training).
- Using binary licensing indicators versus continuous licensing rates.
- Incorporating broader institutional variables beyond licensing.

---

### Final specification

Entry Barrier is defined as a composite index capturing labor supply rigidity through two components:

- Human Capital Barrier, constructed as the mean of normalized education, experience, and training requirements
- Institutional Entry Barrier, proxied by occupational licensing rate

The final index is computed as:

Entry Barrier =
0.7 ? Human Capital Barrier
+
0.3 ? Institutional Entry Barrier

---

### Rationale

- Disaggregating human capital into education, experience, and training improves transparency and interpretability relative to Job Zone.
- Licensing rate provides a continuous measure of institutional entry restrictions while maintaining data availability.
- The weighting scheme reflects the dominant role of human capital requirements in determining entry barriers.
- Separating Entry Barrier from regulatory and responsibility constraints preserves conceptual clarity across framework dimensions.

---

### Impact on results

- Increased granularity allows better differentiation between occupations with similar overall preparation levels.
- Improved alignment between conceptual definition and empirical measurement.
- Enhanced interpretability of the index as a measure of labor supply rigidity.
- Reduced risk of conceptual overlap with Temporal Dynamics components.

---

### Notes

- Job Zone is retained as a potential robustness benchmark but is not used in the baseline specification.
- Missing licensing values are operationally treated as absence of formal institutional restriction in the baseline implementation.

---
