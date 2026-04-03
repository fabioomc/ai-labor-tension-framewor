# Layer 4 Methodological Notes

This note records the current methodological decisions for **Layer 4 - Semantic Integration**.

Its purpose is to make explicit:

- what the main analytical maps are
- what each map is allowed to claim
- how additional variables interact with each map
- what is treated as synthesis rather than primary interpretation
- which alternative designs were considered and re-scoped

This note should be read together with:

- `docs/semantic_integration/framework_integration.md`
- `docs/semantic_integration/regime_logic.md`
- `docs/semantic_integration/sql_architecture.md`

---

# 1. Core Design Decision

Layer 4 is now organized around **two primary maps**, not three.

These are:

- `AI Labor Map`
- `Temporal Pressure Map`

The earlier `task_displacement_pressure x temporal_pressure` space is retained only as a **secondary technical analysis**.

This change was made to preserve interpretive clarity.

The key principle is:

- a quadrant only has meaning inside the map that generates it

Layer 4 therefore treats map-specific quadrants as the primary interpretive units and avoids mixing quadrants from different maps as if they were one natural classification.

---

# 2. Primary Map 1: AI Labor Map

Crossover:

- `exposure x ai_integration_potential`

Question answered:

- how does AI relate to the internal structure of occupational work?

Interpretive focus:

- substitution pressure versus complementarity potential

Official quadrants:

- `displacement_risk`
- `augmented_occupations`
- `stable_occupations`
- `human_advantage_occupations`

What this map is allowed to say:

- whether AI appears more substitution-oriented or complement-oriented in the structure of work
- whether AI pressure appears structurally low

What this map is not allowed to say by itself:

- how quickly the change will materialize
- how the labor market will absorb the change
- how large the systemic stakes are

---

# 3. Primary Map 2: Temporal Pressure Map

Crossover:

- `exposure x institutional_friction`

Question answered:

- how quickly can the technological potential of AI materialize in practice?

Interpretive focus:

- implementation speed versus institutional or organizational drag

Official quadrants:

- `fast_disruption`
- `constrained_disruption`
- `low_relevance`
- `protected_stability`

What this map is allowed to say:

- whether AI transformation appears fast, constrained, low-relevance, or protected

What this map is not allowed to say by itself:

- whether AI enters mainly as substitution or complementarity
- whether the market is strong or weak
- whether the occupation carries high systemic weight

---

# 4. Additional Interpretive Layers

The main additional layers are:

- `market_pressure`
- `entry_barrier`
- `economic_stakes`

These variables do **not** redefine quadrants.

They answer contextual questions on top of the primary maps.

## Over the AI Labor Map

### `market_pressure`

Question:

- this occupation is in this structural AI quadrant, but is the surrounding labor market strong or weak?

### `entry_barrier`

Question:

- this occupation is in this structural AI quadrant, but does labor supply adjust easily or with rigidity?

### `economic_stakes`

Question:

- this occupation is in this structural AI quadrant, but does it matter little or a lot in systemic scale?

## Over the Temporal Pressure Map

### `market_pressure`

Question:

- this occupation is in this temporal quadrant, but is the market environment still active or already weak?

### `entry_barrier`

Question:

- this occupation is in this temporal quadrant, but would labor supply adapt quickly or slowly?

### `economic_stakes`

Question:

- this occupation is in this temporal quadrant, but how important is that temporal configuration in economic scale?

## Interpretive Flags

Layer 4 avoids flags that simply duplicate quadrant membership.

The retained flags therefore come from the interpretive layers rather than the primary maps:

- `high_market_pressure_flag`
- `low_market_pressure_flag`
- `high_entry_barrier_flag`
- `systemic_importance_flag`

These flags are intended to mark:

- strong labor demand
- weak labor demand or decline
- rigid occupational adjustment
- high systemic magnitude

---

# 5. Derived Indices

Layer 4 keeps two derived indices as official:

- `task_displacement_pressure`
- `temporal_pressure`

They remain useful because they answer real questions.

## `task_displacement_pressure`

Question:

- what is the net displacement pressure once substitution and complementarity are considered together?

Role:

- summary metric
- ranking variable
- filter variable
- synthesis input

## `temporal_pressure`

Question:

- what is the net temporal pressure of AI materialization?

Role:

- summary metric
- ranking variable
- filter variable
- synthesis input

Methodological decision:

- these indices are retained, but they are no longer treated as central overlays of the two primary maps

Reason:

- each is already a condensed expression of a crossover logic
- using them as primary overlays risks blurring the distinction between map-level interpretation and derived synthesis

---

# 6. Secondary Official Synthesis

Layer 4 no longer keeps a rule-based integrated regime label.

The official secondary synthesis is now limited to:

- `task_displacement_pressure`
- `temporal_pressure`
- cross-map quadrant combinations

Reason:

- a synthetic regime label compressed too many logics into one field
- the resulting categories were harder to justify than the primary maps themselves
- the two primary maps plus contextual overlays are clearer and analytically stronger

---

# 7. Quadrant Combinations Across the Two Primary Maps

Combinations such as:

- `displacement_risk + fast_disruption`
- `displacement_risk + constrained_disruption`
- `augmented_occupations + fast_disruption`
- `stable_occupations + protected_stability`

are methodologically promising.

Current status:

- exploratory

Potential future status:

- secondary interpretive layer

Reason:

- these combinations preserve the integrity of the two primary maps
- and may prove more interpretable than collapsing everything into a single derived-space map

They should be tested empirically before being promoted into the official presentation core.

---

# 8. Secondary Technical Analysis

The `task_displacement_pressure x temporal_pressure` space is retained for now as a **secondary technical analysis**.

Its role is:

- technical synthesis
- ranking intensity plus urgency
- internal analytical checks
- optional secondary charting

Its role is not:

- primary map of Layer 4
- dominant public-facing interpretation

Retention rule:

- keep it while it adds analytical value
- remove it later if it does not generate distinct insight beyond the two-map core

---

# 9. Why This Architecture Was Chosen

This architecture was chosen because it:

- keeps the framework easier to explain
- avoids mixing quadrants from different maps
- distinguishes clearly between primary interpretation and derived synthesis
- leaves room for secondary synthesis without forcing it too early
- improves the treatment of boundary cases that were being obscured by an overly compressed integrated reading

---

# 10. Working Rule for Layer 4

The practical working rule is:

- two primary maps define the interpretive core
- contextual variables qualify those maps
- derived indices support synthesis and ranking
- cross-map quadrant combinations stay exploratory until they prove stable and useful
