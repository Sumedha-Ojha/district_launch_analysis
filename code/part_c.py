import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from part_a import build_clean_data
from helpers import count_distinct, fmt


def score_districts(df, w_growth, w_literacy, w_internet):
    out = df.copy()
    for col, out_col in [
        ("growth_pct", "z_growth"),
        ("literacy_pct", "z_literacy"),
        ("internet_users_pct", "z_internet"),
    ]:
        mean_val = out[col].mean()
        std_val = out[col].std()
        out[out_col] = (out[col] - mean_val) / std_val
    out["score"] = (
        w_growth * out["z_growth"]
        + w_literacy * out["z_literacy"]
        + w_internet * out["z_internet"]
    )
    return out.sort_values(by="score", ascending=False)


def run_part_c():
    _, _, _, tier2, _ = build_clean_data()

    base_ranked = score_districts(tier2, 0.40, 0.30, 0.30)
    top10 = base_ranked.head(10)[
        ["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]
    ]
    top10.to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")

    base_ids = set(top10["district_id"].tolist())

    alt_weights = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50),
    }

    overlaps = {}
    alt_top10_sets = []
    for name, (wg, wl, wi) in alt_weights.items():
        alt_ids = set(score_districts(tier2, wg, wl, wi).head(10)["district_id"].tolist())
        overlaps[name] = len(base_ids.intersection(alt_ids))
        alt_top10_sets.append(alt_ids)

    stable_ids = sorted(base_ids.intersection(*alt_top10_sets))
    stable_str = "; ".join(str(int(x)) for x in stable_ids) if stable_ids else "none"

    rank_1 = base_ranked.iloc[0]
    rank_2 = base_ranked.iloc[1]
    rank_3 = base_ranked.iloc[2]
    rank_10 = base_ranked.iloc[9]
    rank_11_score = float(base_ranked.iloc[10]["score"])

    results = {
        "rank_1_district_id": int(rank_1["district_id"]),
        "rank_1_score": float(rank_1["score"]),
        "rank_2_district_id": int(rank_2["district_id"]),
        "rank_2_score": float(rank_2["score"]),
        "rank_3_district_id": int(rank_3["district_id"]),
        "rank_3_score": float(rank_3["score"]),
        "rank_10_district_id": int(rank_10["district_id"]),
        "rank_10_score": float(rank_10["score"]),
        "rank_11_score": rank_11_score,
        "overlap_with_base_growth": int(overlaps["growth"]),
        "overlap_with_base_literacy": int(overlaps["literacy"]),
        "overlap_with_base_digital": int(overlaps["digital"]),
        "stable_in_all_four_count": int(len(stable_ids)),
        "stable_in_all_four_ids": stable_str,
        "top10_states_distinct": count_distinct(top10["state"]),
    }

    ordered_keys = [
        "rank_1_district_id", "rank_1_score", "rank_2_district_id", "rank_2_score",
        "rank_3_district_id", "rank_3_score", "rank_10_district_id", "rank_10_score",
        "rank_11_score", "overlap_with_base_growth", "overlap_with_base_literacy",
        "overlap_with_base_digital", "stable_in_all_four_count", "stable_in_all_four_ids",
        "top10_states_distinct",
    ]
    with open("outputs/part_c_results.txt", "w") as f:
        for k in ordered_keys:
            f.write(f"{k} = {fmt(results[k])}\n")


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    run_part_c()