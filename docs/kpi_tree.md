# KPI Tree: India Tier-2 Consumer-Brand Launch Shortlist

This KPI tree defines the North Star metric for the ten-district Tier-2 launch shortlist, decomposes it into its three weighted influencing criteria, and pairs it with guardrails to protect purchasing power and data integrity. All values are taken from the repository's committed outputs (`outputs/part_a_results.txt` and `outputs/part_c_top10.csv`).

## KPI Tree Overview

- **North Star: Launch Attractiveness of the Shortlist**
  - **Formula / Source:** Mean of `score` across the 10 rows of `outputs/part_c_top10.csv` (`0.40 × mean(z_growth) + 0.30 × mean(z_literacy) + 0.30 × mean(z_internet)`)
  - **Current Value:** `1.2813`
  - **Owning Team:** Strategy & Market Expansion Lead

  - **Influencing Metrics (Weighted Criteria)**
    - **1. Shortlist Population Growth Criterion (`mean_z_growth`)**
      - **Formula / Source:** Mean of `z_growth` across the 10 rows of `outputs/part_c_top10.csv`, where `z_growth = (growth_pct - mean(growth_pct)) / std(growth_pct)` over the Tier-2 pool
      - **Current Value:** `1.5227`
      - **Owning Team:** Market Expansion Analytics Team
      - **How it moves the North Star:** Because growth carries the largest weight (`0.40`), a one-unit increase in the shortlist's average `z_growth` raises the North Star score by `0.40` points.
    - **2. Shortlist Literacy Criterion (`mean_z_literacy`)**
      - **Formula / Source:** Mean of `z_literacy` across the 10 rows of `outputs/part_c_top10.csv`, where `z_literacy = (literacy_pct - mean(literacy_pct)) / std(literacy_pct)` over the Tier-2 pool
      - **Current Value:** `1.2624`
      - **Owning Team:** Consumer Insights & Research Team
      - **How it moves the North Star:** Carrying a weight of `0.30`, every one-unit increase in the shortlist's average `z_literacy` raises the North Star score by `0.30` points.
    - **3. Shortlist Digital Adoption Criterion (`mean_z_internet`)**
      - **Formula / Source:** Mean of `z_internet` across the 10 rows of `outputs/part_c_top10.csv`, where `z_internet = (internet_users_pct - mean(internet_users_pct)) / std(internet_users_pct)` over the Tier-2 pool
      - **Current Value:** `0.9782`
      - **Owning Team:** Digital Channels & E-Commerce Team
      - **How it moves the North Star:** Carrying a weight of `0.30`, every one-unit increase in the shortlist's average `z_internet` raises the North Star score by `0.30` points.

  - **Guardrail Metrics**
    - **1. Tier-2 Mean Per-Capita Income (`tier2_mean_income_inr`)**
      - **Formula / Source:** `tier2_mean_income_inr` from `outputs/part_a_results.txt`
      - **Current Value:** `INR 85,338.1682` (85338.1682 Rupees)
      - **Owning Team:** Commercial Finance & Pricing Team
      - **Risk if North Star is pushed:** Pushing the weighted score solely on growth, literacy, and internet adoption without tracking income could select districts with lower purchasing power and weaker brand affordability because income is excluded from the scoring formula.
    - **2. Share of Imputed Internet Values (`blank_internet / economy_rows`)**
      - **Formula / Source:** `blank_internet / economy_rows` from `outputs/part_a_results.txt` (`14 / 246`)
      - **Current Value:** `0.0569` (5.69%)
      - **Owning Team:** Data Engineering Team
      - **Risk if North Star is pushed:** Optimising the shortlist aggressively on `z_internet` without monitoring imputation increases the risk that districts with missing, mean-filled internet values distort the top-ten ranking.
    - **3. Districts Lost to the Join (`economy_only_rows`)**
      - **Formula / Source:** `economy_only_rows = economy_rows - inner_merge_rows` from `outputs/part_a_results.txt` (`246 - 236`)
      - **Current Value:** `10` districts
      - **Owning Team:** Data Governance & Master Data Team
      - **Risk if North Star is pushed:** Focusing narrowly on maximising the score of the matched pool could overlook high-potential districts that were dropped before scoring simply because their demographic records were missing.
    - **4. Districts Dropped for Zero 2021 Population**
      - **Formula / Source:** `inner_merge_rows - rows_after_dropping_zero_population` from `outputs/part_a_results.txt` (`236 - 234`)
      - **Current Value:** `2` districts
      - **Owning Team:** Demographic Data Quality Team
      - **Risk if North Star is pushed:** Chasing a higher shortlist score without resolving zero-population records permanently excludes those districts from consideration even if their true growth rates would otherwise qualify them.


     This KPI tree is descriptive because it summarises the current relative standing of the cleaned Tier-2 district pool based on observed indicators, and Part C turns it into a prescriptive decision tool by applying pinned weights and sensitivity checks to recommend which ten districts should be shortlisted for launch.

## North Star Reconciliation

Using the exact weights from Part C (`0.40` growth, `0.30` literacy, `0.30` internet adoption) and the shortlist means from `outputs/part_c_top10.csv`:


0.40 × mean(z_growth) + 0.30 × mean(z_literacy) + 0.30 × mean(z_internet)
= (0.40 × 1.5227) + (0.30 × 1.2624) + (0.30 × 0.9782)
= 0.60908 + 0.37872 + 0.29346
= 1.28126 ≈ 1.2813 (North Star)