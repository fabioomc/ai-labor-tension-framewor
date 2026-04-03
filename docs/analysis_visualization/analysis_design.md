# Analysis & Visualization Design

This document describes how the framework results will be interpreted, analyzed, and communicated.

While the framework produces quantitative indicators, additional analytical structures are useful for interpreting results across the labor market.

These include:

- macro occupational groups
- representative occupations
- interpretive frameworks for visualizations

---

# 1. Macro Occupational Groups

To facilitate interpretation, occupations can be grouped into broader labor market categories.

These groups approximate the structure of SOC / O*NET occupational families.

Example groups:

administrative / clerical  
sales & customer service  
healthcare practitioners  
healthcare support  
technology & data  
education  
business & finance  
creative  
production / manual  
transportation / logistics  
management  

These groupings allow the framework to be interpreted at a **higher structural level**, rather than focusing only on individual occupations.

---

# 2. Representative Occupations

In addition to large-scale occupational analysis, a set of **representative occupations** may be used to illustrate the framework.

These occupations serve as concrete examples when presenting results.

Example occupations:

cashier  
customer service representative  
accountant  
financial analyst  
radiologist  
physician  
teacher  
truck driver  
warehouse worker  
marketing specialist  
software developer  
data scientist  
graphic designer  
lawyer  
paralegal  
HR specialist  

These examples help communicate the framework and illustrate different regions of the AI Labor Map.

---

# 3. Analytical Use of the Framework

The framework enables several forms of analysis:

Occupational risk analysis  
Identify occupations with high displacement pressure.

Augmentation analysis  
Identify occupations where AI may complement human work.

Labor market resilience analysis  
Identify occupations with high transition potential.

Structural labor market analysis  
Analyze clusters of occupations across the labor market.

---

# 4. Two-Map Core

The interpretive core of the framework analysis layer is built around **two primary maps** exposed by the semantic integration layer.

## AI Labor Map

Axes:

X-axis  
Exposure

Y-axis  
AI Integration Potential

Question:

- how does AI relate to the internal structure of occupational work?

Quadrants:

Displacement Risk  
High Exposure + Low AI Integration Potential

Augmented Occupations  
High Exposure + High AI Integration Potential

Stable Occupations  
Low Exposure + Low AI Integration Potential

Human Advantage Occupations  
Low Exposure + High AI Integration Potential

## Temporal Pressure Map

Axes:

X-axis  
Exposure

Y-axis  
Institutional Friction

Question:

- how quickly can AI materialize in practice?

Quadrants:

Fast Disruption  
High Exposure + Low Institutional Friction

Constrained Disruption  
High Exposure + High Institutional Friction

Low Relevance  
Low Exposure + Low Institutional Friction

Protected Stability  
Low Exposure + High Institutional Friction

---

# 5. Additional Interpretive Layers

The main contextual layers over the two primary maps are:

- `market_pressure`
- `entry_barrier`
- `economic_stakes`

These variables do not redefine quadrants.

They answer secondary questions such as:

- is the occupation in a strong or weak labor market?
- does labor supply adjust easily or with rigidity?
- does this occupational position matter little or a lot in economic scale?

---

# 6. Secondary Synthesis

The analysis layer also keeps:

- `task_displacement_pressure`
- `temporal_pressure`

These should be read as **secondary synthesis layers**, not as substitutes for the two primary maps.

The `task_displacement_pressure x temporal_pressure` space may still be used as a technical analytical view, but it is not part of the main interpretive core.

---

# 7. Visualization Strategy

The primary visuals of Layer 5 are:

- the `AI Labor Map`
- the `Temporal Pressure Map`

Additional visualization variables may include:

Point size  
Economic stakes

Point color  
Market pressure, entry barrier, or economic stakes

Density contours may be added to identify structural clusters.

---

# 8. Communication Strategy

The framework is designed to support:

research analysis  
policy discussion  
public communication of AI labor dynamics  

Representative occupations and macro groups help translate the framework into interpretable narratives.
