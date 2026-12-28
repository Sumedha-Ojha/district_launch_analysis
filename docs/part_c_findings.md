# Part C Findings — Launch Shortlist and Caveats

(a) Top 10 Tier-2 shortlist:                                                                                                                          
| district_id | state | district | score |
| :--- | :--- | :--- | :---: |
| 1225 | West Bengal | Jainagar | 1.9207 |
| 1130 | Tamil Nadu | Jaigarh | 1.5845 |
| 1150 | Kerala | Surnagar | 1.5521 |
| 1146 | Kerala | Shivgarh | 1.3984 |
| 1123 | Tamil Nadu | Devora | 1.2279 |
| 1148 | Kerala | Devganj | 1.1946 |
| 1210 | Odisha | Bhaur | 1.0724 |
| 1125 | Tamil Nadu | Lakpally | 1.0523 |
| 1142 | Kerala | Laknagar | 0.9229 |
| 1167 | Punjab | Ramwada | 0.8868 |

 (b) Stability vs. borderline districts : `[6]` districts stay in the top ten across the base weighting and all three alternative weight sets (`stable_in_all_four_ids = [1123; 1130; 1146; 1148; 1150; 1225]`). The remaining districts in the base top ten are borderline. Leadership can commit launch scouting immediately to the stable districts while subjecting the borderline districts to secondary market checks (e.g., local distribution, retail density, income in INR).

(c) Cut-off gap:  The gap between rank 10 (`[0.8868]`) and rank 11 (`[0.7915]`) is `[0.8868 - 0.7915]`, which shows how sensitive the final shortlist slot is to small shifts in data or weights.

(d) Geographic spread:  The shortlist spans `[5]` distinct states. Spreading launch markets across many states raises logistics, regional marketing, and regulatory coordination costs.

(e) Caveats:  First, the weights (`0.40 / 0.30 / 0.30`) are a strategic judgement, not a statistical finding. Second, the indicators reflect correlation rather than causation, so high scores do not guarantee sales lift. Third, the dataset relies on synthetic district averages over a single census interval rather than live customer-level demand.