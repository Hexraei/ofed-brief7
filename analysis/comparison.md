# Comparison: figures read straight from the raw files vs the Python script

"Raw" means the number as printed in the original CSV (what you would read in a spreadsheet: the published State total row, or a column sum of the district rows). "Script" means `scripts/analysis.py` working from `clean/`.

| Figure | Raw file | Script | Match |
|---|---|---|---|
| Paddy 2014-15 state total (published row) | 7,949,437 | 7,949,437 | yes |
| Paddy 2014-15 sum of 31 districts | 7,949,437 | 7,949,437 | yes |
| Sugarcane 2014-15 state total (published row) | 28,092,784 | 28,092,784 | yes |
| Sugarcane 2014-15 sum of 31 districts | 28,092,784 | 28,092,784 | yes |
| Paddy 2018-19 state total (published row) | 6,638,450 | 6,638,450 | yes |
| Paddy 2018-19 sum of 31 districts | 6,638,450 | 6,638,450 | yes |
| Sugarcane 2018-19 state total (published row) | 17,153,978 | 17,153,978 | yes |
| Sugarcane 2018-19 sum of 31 districts | 17,153,978 | 17,153,978 | yes |
| Paddy 2019-20 state total (published row) | 6,131,550 | 6,131,550 | yes |
| Paddy 2019-20 sum of 31 districts | 6,131,550 | 6,131,550 | yes |
| Sugarcane 2019-20 state total (published row) | 17,096,340 | 17,096,340 | yes |
| Sugarcane 2019-20 sum of 31 districts | 17,096,340 | 17,096,340 | yes |

Published state totals matched the script in 6 of 6 cases.

Other figures used in the write-up, all from the script: paddy change 2014-15 to 2019-20 = -22.9%; sugarcane change = -39.1%; top 3 paddy districts in 2019-20 hold 31.1% of state paddy; top 10 hold 75.0%; the five biggest sugarcane losers account for 72.5% of the statewide sugarcane fall.

Mismatch notes: district sums differ from published totals by rounding only (largest gap under 0.001%), except as shown above.
