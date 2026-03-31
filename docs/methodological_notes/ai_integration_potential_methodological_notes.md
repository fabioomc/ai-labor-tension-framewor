## Methodological Development Notes

## AI Integration Potential

### Initial specification

The module was originally defined as **Transition Potential**, intended to measure the capacity of occupations to adapt to AI rather than be replaced by it.

It was constructed using four dimensions:

- Cognitive Adaptability
- Complex Problem Solving
- Relational Complexity
- Physical Task Intensity

Each dimension was computed using O*NET variables (Abilities, Skills, Work Activities), normalized, and combined using an activation rule based on relative thresholds within each occupation. The final index was computed as the mean of active dimensions.

---

### Identified issues

- Conceptual conflation between:
  - resistance to automation
  - adaptability to AI
  - task complexity
  - human irreplaceability

- Physical tasks were incorrectly treated as increasing integration potential despite low compatibility with AI systems.

- Creative and analytical variables were selected based on non-substitutability rather than complementarity.

- The activation rule introduced instability:
  - excluded relevant dimensions
  - included irrelevant ones
  - distorted relative importance

- All dimensions were treated as positive contributors, ignoring non-integrable tasks.

- Aggregation using thresholds and simple averages produced inconsistent rankings.

- Percentile normalization distorted occupational structure:
  - reduced variation across dimensions
  - increased dependence on physical constraint
  - weakened alignment with task composition

- Continuous weighting introduced structural bias:
  - unequal variable representation across dimensions
  - weights affecting relative importance rather than integrability

- Variable selection reduced coverage:
  - some occupations lacked mapped variables
  - produced missing scores unrelated to economic structure

---

### Alternatives considered

- Retaining threshold-based activation
- Percentile normalization versus raw aggregation
- Modeling physical tasks as:
  - positive contributor
  - negative contributor
  - structural constraint (selected)

- Continuous weights versus binary classification
- Separating task presence (importance) from integrability (weights)
- Modeling integration as:
  - intensity (weighted aggregation)
  - proportion of integrable tasks

---

### Final specification

The module was reformulated as **AI Integration Potential**, defined as:

> The degree to which the non-substitutable components of an occupation can be augmented by AI.

Structure:

- Relational / Interpersonal Integration
- Coordination & Organizational Integration
- Cognitive / Strategic Integration
- Technical / Creative Integration
- Physical Constraint

Methodology:

1. Use the full Work Activities (Importance) dataset as base

2. Classify activities into:
   - integration domain (mapped activities)
   - physical constraint
   - non-integrable remainder

3. Assign integration weights reflecting degree of AI complementarity

4. Compute variable-level scores:

   variable_score = ?(importance ? weight) / ?(weight)

5. Aggregate across domains:

   integration_domain_mean = mean(variable_scores)

6. Compute physical intensity:

   Physical Intensity = ?(physical importance) / ?(all activity importance)

7. Apply constraint:

   AI Integration Potential =
   integration_domain_mean ? (1 ? Physical Intensity)

---

### Implementation adjustments

- Removed pre-filtering of activities to avoid loss of occupational coverage
- Ensured full occupational universe is preserved through left joins
- Restricted aggregation to mapped integration variables only at computation stage
- Maintained consistent denominator with Exposure for physical intensity
- Avoided imputation of missing values

---

### Coverage

- Coverage is determined by availability of Work Activities (Importance) data
- Missing cases correspond to:
  - residual categories ("All Other")
  - military occupations
  - occupations without Work Activities data

- Missing values are structural and retained as NaN

---

### Validation

Inspection was conducted using:

- Top 20 occupations (detailed domain decomposition)
- Bottom 20 occupations (detailed domain decomposition)
- Distribution summary statistics

Findings:

- High integration scores are associated with:
  - multi-domain contributions
  - low physical intensity
  - cognitively and relationally structured tasks

- Low integration scores are associated with:
  - high physical intensity
  - operational or routine task structure
  - low domain-level scores across all dimensions

- Domain contributions are heterogeneous:
  - no single domain systematically dominates
  - different occupations exhibit different integration pathways

- Physical constraint moderates scores without dominating them

- Dispersion across domains remains within expected bounds

---

### Notes

- The model operates on O*NET Work Activities (Importance)
- Conceptual grouping ensures comparability across domains
- Integration weights are bounded and theory-driven
- Missing values reflect data availability, not model failure

---
