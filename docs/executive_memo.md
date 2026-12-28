# Executive Memo: India Tier-2 Launch Shortlist

**To:** Leadership Team  
**From:** Strategy Team  
**Subject:** Shortlisting Ten Tier-2 Districts for Next Year's Launch

**The Problem.** We need a defensible shortlist of ten Tier-2 Indian districts for next year's consumer-brand launch so field, supply, and marketing teams can commit capital without overextending.

**The Challenge.** Our two source tables arrived with defects—duplicate rows, inconsistent state spellings, impossible literacy entries above 100%, blank digital-adoption cells, zeroed 2021 populations, and districts unmatched across files—that could bias rankings before scoring begins. Statistically, high correlation across indicators risks double-counting the same market trait, district averages can mask local shopper pockets, and the data is synthetic from one interval, so cause unknown for any real-world lift.

**The Resolution.** After applying the pinned cleaning rules and z-score formula (`0.40` growth, `0.30` literacy, `0.30` internet, excluding income), we recommend launching in the top ten districts led by district id `rank_1_district_id=1225` ` (score  1.9207), `with `rank_10_district_id=1167` at the cut-off (`rank_10_score=0.8868`) versus `rank_11_score=0.7915` at rank eleven, spanning `top10_states_distinct=5` states. Treat districts stable across all four weight sets (`stable_in_all_four_count=1123; 1130; 1146; 1148; 1150; 1225` districts) as core waves and borderline districts as conditional pilots.

The one caveat that could change this shortlist is weight sensitivity: shifting emphasis toward growth, literacy, or digital adoption can swap borderline entrants. **Next step:** Strategy Lead to circulate the final `outputs/part_c_top10.csv` and sensitivity table for sign-off by 2027-01-15.