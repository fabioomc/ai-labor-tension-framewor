# Layer 4 Map Logic

This document formalizes the interpretive logic used in Layer 4.

Its goal is to make explicit:

- how the main maps are defined
- how quadrant and region labels are assigned
- how bands differ from quadrants
- how to interpret these labels when writing analysis and conclusions

This document should be read together with:

- `docs/semantic_integration/framework_integration.md`
- `docs/semantic_integration/methodological_notes.md`
- `scripts/build_layer_4_datasets.py`

---

# 1. General Principle

Layer 4 does **not** create new base-module indices.

Instead, it:

- integrates the module outputs into a common occupational base
- creates interpretive segments on top of those outputs
- uses those segments to structure comparison, visualization, and narrative interpretation

This means that:

- module definitions remain anchored in the module notes and module notebooks
- Layer 4 is responsible for **classification, segmentation, and interpretive organization**

---

# 2. Band Logic

The following variables are segmented into three bands:

- `exposure`
- `ai_integration_potential`
- `institutional_friction`
- `market_pressure`
- `entry_barrier`
- `economic_stakes`
- `task_displacement_pressure`
- `temporal_pressure`

Band labels:

- `low`
- `medium`
- `high`

Current implementation:

- tercile-based classification using empirical quantiles over non-missing values

Interpretive meaning:

- bands are **relative to the current occupational distribution**
- they are univariate cuts
- they do not replace map quadrants

Use bands for:

- tighter filtering
- stricter ranking
- context inside a quadrant

---

# 3. Main Map Logic

Layer 4 treats the first two maps below as the **primary interpretive core**.

The integrated pressure space is retained, but only as a **secondary technical analysis**.

## AI Labor Map

Axes:

- X-axis: `exposure`
- Y-axis: `ai_integration_potential`

Quadrants are assigned using the empirical median of each axis.

Quadrants:

- `displacement_risk`
  - high `exposure`
  - low `ai_integration_potential`

- `augmented_occupations`
  - high `exposure`
  - high `ai_integration_potential`

- `stable_occupations`
  - low `exposure`
  - low `ai_integration_potential`

- `human_advantage_occupations`
  - low `exposure`
  - high `ai_integration_potential`

Regions use tercile bands of both axes:

- `low_exposure_low_ai_integration`
- `low_exposure_medium_ai_integration`
- `low_exposure_high_ai_integration`
- `medium_exposure_low_ai_integration`
- `medium_exposure_medium_ai_integration`
- `medium_exposure_high_ai_integration`
- `high_exposure_low_ai_integration`
- `high_exposure_medium_ai_integration`
- `high_exposure_high_ai_integration`

## Temporal Pressure Map

Axes:

- X-axis: `exposure`
- Y-axis: `institutional_friction`

Quadrants are assigned using the empirical median of each axis.

Quadrants:

- `fast_disruption`
  - high `exposure`
  - low `institutional_friction`

- `constrained_disruption`
  - high `exposure`
  - high `institutional_friction`

- `low_relevance`
  - low `exposure`
  - low `institutional_friction`

- `protected_stability`
  - low `exposure`
  - high `institutional_friction`

Important analytical distinction:

- `institutional_friction` is a barrier to AI implementation
- it is **not** the same thing as `entry_barrier`, which refers to labor supply rigidity

Regions use tercile bands of both axes:

- `low_exposure_low_institutional_friction`
- `low_exposure_medium_institutional_friction`
- `low_exposure_high_institutional_friction`
- `medium_exposure_low_institutional_friction`
- `medium_exposure_medium_institutional_friction`
- `medium_exposure_high_institutional_friction`
- `high_exposure_low_institutional_friction`
- `high_exposure_medium_institutional_friction`
- `high_exposure_high_institutional_friction`

## Integrated Pressure Map (Secondary Technical Analysis)

Axes:

- X-axis: `task_displacement_pressure`
- Y-axis: `temporal_pressure`

Quadrants are assigned using the empirical median of each axis.

Quadrants:

- `accelerated_displacement`
- `latent_displacement`
- `rapid_reorganization`
- `buffered_stability`

This space is retained for:

- technical ranking
- intensity plus urgency checks
- secondary charting

It is not part of the main public-facing interpretive core.

---

# 4. Flag Logic

The current Layer 4 flags are:

- `high_market_pressure_flag`
  - `market_pressure_band = high`

- `low_market_pressure_flag`
  - `market_pressure_band = low`

- `high_entry_barrier_flag`
  - `entry_barrier_band = high`

- `systemic_importance_flag`
  - `economic_stakes_band = high`

These flags are retained because they are not redundant with map axes or quadrants.

They are intended for:

- filtering
- ranking
- highlighting contextual pressure, decline, rigidity, and importance

---

# 5. Secondary Synthesis Logic

Layer 4 no longer uses an integrated regime label.

The official secondary synthesis layer is limited to:

- `task_displacement_pressure`
- `temporal_pressure`
- `primary_map_quadrant_combination`

Interpretive rule:

- map-based interpretation comes first
- derived synthesis comes second
- no synthetic label should replace the direct reading of the two primary maps

---

# 6. How to Use These Labels in Analysis

These labels are interpretive tools, not ontological truths.

They should be used to:

- structure comparison
- organize visualization
- support map-based interpretation
- identify families of occupations with similar dynamics

They should **not** be used to:

- imply deterministic outcomes
- claim exact future trajectories
- treat relative categories as fixed absolute thresholds

## Recommended Analytical Language

Prefer:

- occupations in `displacement_risk` tend to combine higher substitution pressure with lower complementarity potential
- occupations in `constrained_disruption` combine elevated exposure with high implementation friction
- within the current occupational distribution, `high` indicates relatively elevated values

Avoid:

- these occupations will definitely disappear
- high means objectively high in all contexts
- the quadrant fully determines future labor market outcomes

---

# 7. Implications for Writing Conclusions

When writing conclusions:

- start with the map-specific quadrant
- add contextual overlays only after the quadrant is established
- use bands as tighter relative cuts, not as substitutes for quadrants
- use `primary_map_quadrant_combination` only when the combination itself adds explanatory value
- treat the integrated pressure space as a technical secondary check, not as the primary public-facing interpretation
