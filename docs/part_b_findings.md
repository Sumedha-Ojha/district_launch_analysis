# Part B Findings — State-Level View and Indicator Overlap

(a) In the Tier-2 pool (`state_count_tier2 = <12>` states), the top state by population growth is `<Tamil Nadu>` at `<15.7766>`%, the top state by literacy is `<Tamil Nadu>` at `< 81.8444>`%, and the top state by internet use is `<Kerela>` at `<46.9667>`%. Compare these three names: if the same state leads all three metrics, one state dominates across every criterion, whereas if different states lead growth versus literacy and internet use, no single state dominates and the shortlist should draw from multiple regions.

(b) From `outputs/part_b_correlation.csv`, the only pair above the `0.70` multicollinearity threshold is `<internet_users_pct & per_capita_income_inr>` (`pairs_above_0_70_count = <1>`), specifically `<internet>` and `<income>` with a correlation of `< 0.8077>`. Because `internet_users_pct` and `per_capita_income_inr` move so closely together, `per_capita_income_inr` receives no weight in the launch score while `internet_users_pct` is retained as one of the three leadership criteria. If both were given weights, the same underlying purchasing-power and digital-readiness signal would be double-counted, artificially inflating scores for high-income, high-internet districts and skewing the shortlist away from growth and literacy.

(c) The remaining criterion pairs show much lower correlations: `growth_pct` with `literacy_pct` is `<0.1664>`, `growth_pct` with `internet_users_pct` is `<-0.0237>`, and `literacy_pct` with `internet_users_pct` is `<0.4018>`. Because these indicators are close to independent of each other, each one captures a distinct dimension of market attractiveness and can be weighted separately without double-counting the same underlying factor.

(d) A lurking variable such as historical state investment in education and telecom infrastructure (or regional urbanisation levels) could explain why a high-literacy district also shows high internet use without literacy directly causing internet adoption, since the correlation matrix shows association rather than causation.

(e) One limitation of using a district average is that it treats every resident as uniform, masking pockets of affluent, digitally active shoppers inside a lower-average district—or large rural, low-income segments inside a higher-average district—that the brand would not actually reach at launch.


