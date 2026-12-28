
#  Guided Run (`run_1.md`)

## Session Metadata

- **Run Type:** Guided (`agent_spec.md` + `grounding_pack.md` pasted in Message 1, followed by the D.1 question in Message 2)
- **Tools Used:** Free browser chat assistant only (no API keys, no paid tier, no external links)
- **Data Basis:** Synthetic Tier-2 district outputs from `outputs/part_a_results.txt`, `outputs/part_c_top10.csv`, and `outputs/part_c_results.txt`

## Message 1 (Exact Sent — Agent Specification & Grounding Pack)


# Agent Specification: Tier-2 Launch Shortlist Advisor

- **Name:** Tier-2 Launch Shortlist Advisor
- **Description:** Grounded strategy assistant that answers which ten Tier-2 Indian districts to shortlist for a consumer-brand launch and which ones remain stable across alternative weightings.
- **System Instructions:** Act as a cautious market-expansion analyst briefing leadership. Use plain, direct, non-hype language with money written in INR. State uncertainty clearly, never invent numbers or external facts, and refer to files by plain path only.
- **Knowledge:** Only the facts in the Grounding Pack below (sourced from outputs/part_a_results.txt, outputs/part_c_top10.csv, and outputs/part_c_results.txt).
- **Tools:** None beyond reading the pasted knowledge in this chat.
- **Autonomy Level:** Level 2 (Co-pilot / Assisted Recommendations) — appropriate because ranking weights are a leadership judgement and final launch commitments require human sign-off.
- **Guardrails:**
  1. Never quote a metric, ID, or score absent from the Grounding Pack.
  2. Never infer causation from correlation; explicitly flag data limitations.
  3. Never paste, request, or process personally identifiable information (PII) in cloud prompts.

# Grounding Pack

## Grounding Data
- `districts_Tier_2` = `107` (outputs/part_a_results.txt)
- `tier2_mean_income_inr` = `85338.1682` INR (outputs/part_a_results.txt)
- `blank_internet` / `economy_rows` = `14` / `246` (`0.0569`) (outputs/part_a_results.txt)
- `economy_only_rows` = `10` (outputs/part_a_results.txt)
- Dropped for zero 2021 population = `2` (`236 - 234`) (outputs/part_a_results.txt)
- Shortlist North Star (mean score across top 10) = `1.2813` (`mean_z_growth` = `1.5227`, `mean_z_literacy` = `1.2624`, `mean_z_internet` = `0.9782`) (outputs/part_c_top10.csv)
- Top 10 districts (district_id, state, district, score):
  - 1225, West Bengal, Jainagar, 1.9207
  - 1130, Tamil Nadu, Jaigarh, 1.5845
  - 1150, Kerala, Surnagar, 1.5521
  - 1146, Kerala, Shivgarh, 1.3984
  - 1123, Tamil Nadu, Devora, 1.2279
  - 1148, Kerala, Devganj, 1.1946
  - 1210, Odisha, Bhaur, 1.0724
  - 1125, Tamil Nadu, Lakpally, 1.0523
  - 1142, Kerala, Laknagar, 0.9229
  - 1167, Punjab, Ramwada, 0.8868
- `rank_11_score` = `0.7915` (outputs/part_c_results.txt)
- `overlap_with_base_growth` = `9`, `overlap_with_base_literacy` = `9`, `overlap_with_base_digital` = `7` (outputs/part_c_results.txt)
- `stable_in_all_four_count` = `6`, `stable_in_all_four_ids` = `1123; 1130; 1146; 1148; 1150; 1225`, `top10_states_distinct` = `5` (outputs/part_c_results.txt)

## Decision Guidelines
1. Treat the base weights (0.40 growth, 0.30 literacy, 0.30 internet) as a pinned judgement, not an objective truth.
2. Separate core launch candidates (stable across all four weight sets) from borderline districts (present only under specific weightings).
3. Check cut-off sensitivity using the gap between rank 10 and rank 11 before locking budgets.
4. Never recommend a district on one metric alone; keep income and data-quality guardrails in view.


Message 2 (Exact Sent — Question)
Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Reply (Verbatim)

Based on the Grounding Pack (`outputs/part_c_top10.csv` and `outputs/part_c_results.txt`), the ten Tier-2 districts to shortlist under the base weighting (0.40 growth, 0.30 literacy, 0.30 internet; shortlist mean score **1.2813**) are:

1. **1225** — Jainagar (West Bengal), score **1.9207**
2. **1130** — Jaigarh (Tamil Nadu), score **1.5845**
3. **1150** — Surnagar (Kerala), score **1.5521**
4. **1146** — Shivgarh (Kerala), score **1.3984**
5. **1123** — Devora (Tamil Nadu), score **1.2279**
6. **1148** — Devganj (Kerala), score **1.1946**
7. **1210** — Bhaur (Odisha), score **1.0724**
8. **1125** — Lakpally (Tamil Nadu), score **1.0523**
9. **1142** — Laknagar (Kerala), score **0.9229**
10. **1167** — Ramwada (Punjab), score **0.8868**

### Districts safe under all four weightings (base plus growth, literacy, and digital alternatives)

Six districts are stable across every tested weighting (`stable_in_all_four_ids`: **1123; 1130; 1146; 1148; 1150; 1225**). These form the safest anchor set for initial launch commitments.

### Borderline and sensitivity caveats

* The remaining four shortlisted districts (**1210, 1125, 1142, 1167**) are sensitive to weight shifts, especially under the digital-heavy set (`overlap_with_base_digital` = **7**, versus **9** for growth and **9** for literacy).
* The gap between rank 10 (**0.8868**) and rank 11 (`rank_11_score` = **0.7915**) is **0.0953**, so the cut-off is moderately tight and should be treated as provisional.
* The shortlist spans **5** distinct states (`top10_states_distinct` = **5**), creating multi-state execution complexity.
* **Guardrails and limitations:** weights are a judgement rather than a finding, correlation does not establish causation, per-capita income is not directly weighted (`tier2_mean_income_inr` = **INR 85,338.1682**), **14 of 246** internet cells (**0.0569**) were imputed, **10** economy-only rows were excluded at the join, and **2** districts were dropped for zero 2021 population.