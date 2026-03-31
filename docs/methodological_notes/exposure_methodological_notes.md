## Methodological Development Notes

## Exposure

### Initial specification

Exposure was defined as a weighted aggregation of AI-compatible cognitive tasks using O*NET Work Activities (IM scale).

The index captured technological compatibility based on structured information processing, pattern recognition, rule-based reasoning, and knowledge interpretation.

A physical constraint was incorporated as a multiplicative penalty using physical task intensity.

---

### Identified issues

- Exposure overestimated substitutability in occupations with physical execution requirements.
- Physical intensity, initially defined as a share of selected activities, was underestimated due to incomplete coverage and proportional aggregation.
- Certain interaction-heavy activities (e.g., assisting, serving, or direct interaction) were initially treated as physical constraints, inflating physical intensity in occupations where execution is not physically limiting.
- The model did not account for **irreducible human task components**, particularly relational and interpersonal activities.
- As a result, some occupations, especially in healthcare and service domains, appeared overly constrained or mischaracterized.

---

### Alternatives considered

- Expanding the set of physical activities to better capture embodied work.
- Increasing the non-linearity of the physical constraint (higher exponents, threshold functions).
- Treating human-related activities exclusively within AI Integration Potential.
- Introducing a separate human constraint outside of Exposure.
- Normalizing Exposure to a 0?1 scale within the module.

---

### Final specification

Exposure is defined as:

Exposure = Exposure_base ? (1 ? Physical Intensity)^2 ? (1 ? Human Intensity)

Where:

- Exposure_base = weighted mean of AI-substitutable tasks
- Physical Intensity = share of total task importance associated with physical activities (full activity set)
- Human Intensity = weighted share of total task importance associated with irreducible human tasks (core and extended activities)

All O*NET Work Activities are explicitly classified into:

- AI-substitutable tasks (Exposure)
- physically constrained tasks
- human-irreducible tasks
- AI-complementary tasks

---

### Rationale

- Substitution depends not only on AI capability but also on constraints imposed by physical execution and human interaction.
- Share-based physical intensity captures structural dependence on embodied tasks.
- Human task intensity captures relational and social dimensions that are not substitutable by AI.
- Separating physical and human domains improves conceptual clarity and avoids conflating interaction with physical execution.
- Integrating both constraints within Exposure ensures that the index reflects **net substitutability**, not theoretical capability.

---

### Impact on results

- Reduction of overestimated Exposure in occupations with physical or interaction-heavy task components.
- Improved allocation between physical and human constraints, particularly in healthcare and service occupations.
- More realistic positioning of interaction-intensive occupations, which remain exposed but not dominant.
- Greater ranking stability and consistency across cognitive domains.
- Clear separation between substitution (Exposure) and complementarity (AI Integration Potential).

---

### Notes

- Conceptual weights refine contributions within substitutable tasks but do not drive overall ranking.
- The classification of tasks across domains ensures full coverage of the occupational task space.
- Exposure is intentionally maintained in its original scale; normalization and distribution alignment are handled in downstream modules.
- Empirical validation using top/bottom decomposition confirms that results are driven by task structure and constraints rather than isolated components.

---
