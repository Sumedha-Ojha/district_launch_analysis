import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from part_a import build_clean_data
from helpers import count_distinct, fmt


def run_part_b():
    _, _, _, tier2, _ = build_clean_data()

    state_table = pd.DataFrame({
        "districts": tier2.groupby("state")["district_id"].count(),
        "mean_growth_pct": tier2.groupby("state")["growth_pct"].mean(),
        "mean_literacy_pct": tier2.groupby("state")["literacy_pct"].mean(),
        "mean_internet_pct": tier2.groupby("state")["internet_users_pct"].mean(),
    }).sort_values(by="mean_growth_pct", ascending=False)

    state_table.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")

    indicators = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]
    corr = tier2[indicators].corr()
    corr.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")

    pairs_above = []
    for i in range(len(indicators)):
        for j in range(i + 1, len(indicators)):
            a, b = indicators[i], indicators[j]
            if abs(float(corr.loc[a, b])) > 0.70:
                pairs_above.append(f"{a} & {b}")

    top_growth_state = state_table["mean_growth_pct"].idxmax()
    top_lit_state = state_table.sort_values(by="mean_literacy_pct", ascending=False).index[0]
    top_net_state = state_table.sort_values(by="mean_internet_pct", ascending=False).index[0]

    results = {
        "state_count_tier2": count_distinct(tier2["state"]),
        "top_state_by_growth": top_growth_state,
        "top_state_growth_pct": float(state_table.loc[top_growth_state, "mean_growth_pct"]),
        "top_state_by_literacy": top_lit_state,
        "top_state_literacy_pct": float(state_table.loc[top_lit_state, "mean_literacy_pct"]),
        "top_state_by_internet": top_net_state,
        "top_state_internet_pct": float(state_table.loc[top_net_state, "mean_internet_pct"]),
        "corr_growth_literacy": float(corr.loc["growth_pct", "literacy_pct"]),
        "corr_growth_internet": float(corr.loc["growth_pct", "internet_users_pct"]),
        "corr_literacy_internet": float(corr.loc["literacy_pct", "internet_users_pct"]),
        "corr_internet_income": float(corr.loc["internet_users_pct", "per_capita_income_inr"]),
        "corr_literacy_income": float(corr.loc["literacy_pct", "per_capita_income_inr"]),
        "pairs_above_0_70": "; ".join(pairs_above) if pairs_above else "none",
        "pairs_above_0_70_count": len(pairs_above),
    }

    ordered_keys = [
        "state_count_tier2", "top_state_by_growth", "top_state_growth_pct",
        "top_state_by_literacy", "top_state_literacy_pct", "top_state_by_internet",
        "top_state_internet_pct", "corr_growth_literacy", "corr_growth_internet",
        "corr_literacy_internet", "corr_internet_income", "corr_literacy_income",
        "pairs_above_0_70", "pairs_above_0_70_count",
    ]
    with open("outputs/part_b_results.txt", "w") as f:
        for k in ordered_keys:
            f.write(f"{k} = {fmt(results[k])}\n")


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    run_part_b()