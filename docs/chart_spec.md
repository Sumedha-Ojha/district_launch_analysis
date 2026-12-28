# Chart Specification (Dashboard Design)

## Chart 1: Tier-2 State Mean Growth vs. Internet Adoption
- **Question:** Which states lead on growth and digital adoption across the Tier-2 pool?
- **Type & rule:** Scatter plot (relationship between two numeric indicators).
- **Axes & units:** X-axis = `mean_growth_pct` (%); Y-axis = `mean_internet_pct` (%).
- **Baseline:** Zero baseline is optional for scatter plots, though including 0% or noting the axis range avoids exaggerating small state gaps (lie factor = 1.0 when linear).
- **Colour:** Sequential saturation for `mean_literacy_pct` using a colour-blind-friendly blue palette (no rainbow).
- **Data table:** Paste all rows from `outputs/part_b_state_table.csv`.

## Chart 2: Indicator Correlation Heatmap
- **Question:** Which indicators overlap above the `0.70` multicollinearity threshold?
- **Type & rule:** Matrix heatmap (relationship across multiple pairs).
- **Axes & units:** Both axes = `growth_pct`, `literacy_pct`, `internet_users_pct`, `per_capita_income_inr` (Pearson *r*, unitless, `-1` to `+1`).
- **Baseline:** Diverging scale centred at `0` so positive and negative correlations are visually distinct.
- **Colour:** Colour-blind-friendly diverging palette (blue for positive, orange for negative, saturation proportional to `|r|`).
- **Data table:** Paste all 4 rows from `outputs/part_b_correlation.csv`.

## Chart 3: Top-10 Launch Shortlist Weighted Score
- **Question:** Which 10 Tier-2 districts score highest, and how steep is the drop-off?
- **Type & rule:** Horizontal bar chart (comparison of ranked categories).
- **Axes & units:** X-axis = `score` (weighted z-score composite); Y-axis = `district (state)`.
- **Baseline:** Zero baseline on the score axis so bar lengths stay strictly proportional to the composite score above the Tier-2 average (lie factor = 1.0).
- **Colour:** Categorical hue (colour-blind-friendly) for `state`, or two-tone highlight distinguishing stable vs. borderline districts.
- **Data table:** Paste all 10 rows from `outputs/part_c_top10.csv`.

## Dashboard Layout
Arrange the three charts in a **tiled** single-page layout: Chart 1 top-left, Chart 2 top-right, and Chart 3 spanning the bottom width. Clicking a state in **Chart 1** acts as the interactive filter for **Chart 3**, and the reader gets a global dropdown filter for **Stability Status (All / Stable in all 4 weightings)** and **State**.