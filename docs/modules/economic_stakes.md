# Economic Stakes

Module: Economic Stakes  
Framework Layer: Economic Impact  
Primary Data Source: BLS Occupational Employment and Wage Statistics (OEWS)  
Output Variable: economic_stakes_score

---

# Definition

Economic Stakes measures the **economic magnitude of occupations within the labor market**, capturing the scale of aggregate economic disruption associated with technological change.

It reflects both:

- the number of workers employed in the occupation  
- the economic value associated with those workers  

Higher Economic Stakes values indicate occupations whose transformation could generate larger labor market and macroeconomic consequences.

---

# Conceptual Logic

Economic Stakes represents the **economic impact dimension** of the AI Labor Tension Framework.

While other modules measure technological feasibility, complementarity, labor market dynamics, and adjustment frictions, Economic Stakes measures the **aggregate economic magnitude of occupational change**.

Within the framework:

Exposure → technological feasibility of substitution  
AI Integration Potential → AI–human complementarity  
Market Pressure → labor demand dynamics  
Entry Barrier → labor supply rigidity  
Temporal Pressure → speed of adjustment  

Economic Stakes → **economic magnitude of impact**

This distinction ensures that the framework separates:

- the likelihood of technological change  
- the economic scale of its consequences  

allowing identification of occupations where similar levels of technological exposure may result in very different aggregate economic effects.

Economic Stakes does not measure technological feasibility, complementarity, or labor market dynamics directly.

---

# Conceptual Structure

Economic Stakes approximates the **economic footprint of an occupation within the labor market**.

This footprint is defined by two components:

1. labor market scale  
2. economic value per worker  

This relationship can be expressed as:

Economic magnitude ≈  
labor market scale × economic value per worker  

In the baseline implementation, this relationship is approximated using two occupation-level variables:

- Employment Scale  
- Wage Value  

Together, these variables capture the **aggregate economic importance of an occupation**.

---

## Employment Scale

Employment Scale captures the number of workers employed in the occupation.

It reflects the **breadth of potential labor market impact**, as changes in large occupations affect a greater number of workers.

Dataset variable:

- TOT_EMP

---

## Wage Value

Wage Value captures the economic value associated with workers in the occupation.

It reflects the **economic value per worker**, allowing differentiation between occupations with similar employment size but different economic importance.

Dataset variable:

- A_MEDIAN

Median wage is used to provide a stable measure of central compensation and reduce sensitivity to extreme values.

---

## Methodological Note — Wage as Economic Value Proxy

Median wage is used as an observable proxy for the economic value associated with labor in each occupation.

It does not measure productivity or total value added directly, but provides a consistent occupation-level indicator of compensation value within the labor market.

This is consistent with the objective of Economic Stakes, which is to capture labor market economic magnitude rather than broader macroeconomic contribution.

---
# Variables

Economic Stakes is constructed from the following variables:

| variable | description |
|---|---|
| TOT_EMP | total employment |
| A_MEDIAN | median annual wage |
| log_employment | log-transformed employment |
| employment_norm | normalized employment scale |
| wage_norm | normalized wage value |

These variables distinguish between:

- raw labor market inputs  
- transformed variables used in index construction

---

# Data Transformation

Economic Stakes applies structured transformations to ensure comparability across variables before aggregation.

---

## Log Transformation

Employment is log-transformed to reduce scale differences across occupations:

log_employment = log(TOT_EMP)

This transformation compresses extreme values while preserving rank ordering.

---

## Methodological Note — Log Transformation

Employment is log-transformed to reduce extreme differences in scale across occupations.

Without transformation, large occupations would mechanically dominate the index, effectively reducing Economic Stakes to a ranking of employment size.

The log transformation preserves rank ordering while compressing scale differences, allowing both employment and wage components to contribute meaningfully to the index.

This ensures that the measure reflects economic magnitude rather than raw size alone.

---

## Normalization

Both dimensions are normalized using Min–Max scaling:

X_normalized = (X − min(X)) / (max(X) − min(X))

Variables normalized:

- log_employment  
- median_wage

---

## Methodological Note — Normalization

Min–Max normalization is applied to ensure comparability between employment and wage variables.

Because these variables are measured in different units and scales, normalization is required prior to aggregation.

This transformation preserves relative ordering while placing both variables on a common scale, enabling meaningful combination in the final index.

---

# Calculation Method

The Economic Stakes index is computed in two steps.

---

### Step 1 — Construct Normalized Components

Employment Scale = normalized log_employment  
Wage Value = normalized median_wage  

These components represent:

- relative labor market scale  
- relative economic value per worker  

---

### Step 2 — Compute Economic Stakes

Economic Stakes =

0.5 × normalized log(employment)  
+  
0.5 × normalized median wage  

This formulation assigns equal weight to labor market scale and wage value, producing an index of aggregate economic magnitude.

---

## Methodological Note — Additive Structure

Economic Stakes is constructed using an additive formulation rather than a multiplicative structure.

A multiplicative formulation (employment × wage) would approximate total wage bill, but would also amplify scale effects and increase sensitivity to extreme values.

The additive formulation preserves interpretability and ensures balanced contributions from employment and wage dimensions.

This allows the index to capture both scale and value without being dominated by either component.

---

## Methodological Note — Equal Weights

Equal weights are used to combine employment and wage components.

This reflects the absence of a clear theoretical basis for prioritizing one dimension over the other in measuring economic magnitude.

Empirical inspection shows that both components contribute meaningfully to the index, with neither dominating the ranking.

The equal-weight specification ensures a balanced representation of labor market scale and economic value.

---

# Economic Stakes Index

The Economic Stakes index represents the **aggregate economic magnitude of occupations within the labor market**. 

It reflects the combined effect of: 
- labor market scale 
- economic value per worker 

The index is normalized to a **0–1 scale**, where higher values indicate occupations whose transformation could generate larger aggregate economic consequences.


---

# Data Sources

Primary dataset:

Bureau of Labor Statistics (BLS)  
Occupational Employment and Wage Statistics (OEWS)

Variables used:

- OCC_CODE  
- OCC_TITLE  
- TOT_EMP  
- A_MEDIAN  

SOC codes allow direct mapping to the occupational classification used across the framework.

---

## Methodological Note — Data Dependency

The Economic Stakes index relies on BLS Occupational Employment and Wage Statistics (OEWS) data and reflects the observed distribution of employment and wages at a given point in time.

It does not capture dynamic changes in employment, productivity, or sectoral composition, and results may vary under alternative data sources or time periods.

---

# Implementation Procedure

1. Import the BLS OEWS dataset  
2. Extract employment and median wage variables  
3. Apply log transformation to employment  
4. Normalize employment and wage variables  
5. Compute the Economic Stakes index  
6. Validate distribution and consistency of results  
7. Integrate the metric into the framework dataset  

---

# Output

The Economic Stakes module produces an occupation-level index representing the **economic magnitude of occupations within the labor market**.

This metric helps identify:

- occupations with large aggregate economic impact  
- areas where technological change may produce significant labor market effects  
- cases where similar technological exposure leads to different economic consequences due to differences in scale and wage structure

---

# Future Extensions (Optional)

Possible extensions include:

- occupational employment share  
- total wage bill  
- sector-level economic exposure  
- regional labor market impacts  

These are not required for the baseline specification.