# Demo video script and shot list (target 2:30, limit 2 to 3 minutes)

Record the screen with your voice. About 300 spoken words plus your own lines, at a calm pace. Edit the lines marked [YOU] so they are true for you.

## Before you record (5 minutes)
- Open a terminal in `~/ofed-brief7` and run `clear`. Make the font large.
- Open these in tabs or windows, in this order: `charts/1_paddy_state_by_year.png`, `charts/2_paddy_top10_2018-19.png`, `charts/3_sugarcane_biggest_losses.png`, `clean/cleaning_log.csv`, `ai_check/reader_tests.md`, `writeup/brief7_writeup.md`.
- Close email, chat and anything private. Check no personal file names show in the file list.
- Fill the [TO FILL] gaps in the write-up first, so you can show real people feedback and the outside AI check.
- Do one dry run with a timer.

## Script and shots

| Time | On screen | Say |
|---|---|---|
| 0:00 to 0:15 | Title: the write-up heading | "I looked at crop production in Tamil Nadu's districts to find a story. My question was: which crops changed the most between 2014-15 and 2018-19, and which districts drove it?" |
| 0:15 to 0:35 | Browser on the three tn.data.gov.in dataset pages (links are in the write-up) | "The data is three tables from the Tamil Nadu open data portal, published by the Department of Economics and Statistics. Each has 31 districts and 12 crops. Only three years are available, so I cannot say anything about the years in between." |
| 0:35 to 1:00 | Terminal: `ls raw clean`, then open `clean/cleaning_log.csv` | "I kept the original files untouched in raw. In clean I made district names match, moved the state total row out of the district rows, and logged every change. The log also flags problems I did not change, such as maize being counted twice in the 2018-19 Other Cereals column." |
| 1:00 to 1:20 | Terminal: `python3 scripts/analysis.py`, then `python3 -m pytest -q scripts/test_analysis.py` | "One script recalculates every number and redraws the charts. Six tests check that district figures add up to the state totals, that no value is negative, and that the chart numbers match the raw files. All six pass." |
| 1:20 to 1:40 | Chart 1 | "Finding one: paddy swings a lot. State output was 7.9 million tonnes in 2014-15 and 6.1 million in 2018-19, which is 23 percent lower. The official handbook fills in the years between: it fell to 3.6 million in 2016-17, then recovered to 7.3 million in 2019-20." |
| 1:40 to 1:55 | Chart 2 | "Finding two: paddy is concentrated. The top 10 districts grow 75 percent. Thanjavur, Tiruvarur and Nagapattinam alone grow 31 percent." |
| 1:55 to 2:15 | Chart 3 | "Finding three: sugarcane fell 39 percent. Villupuram alone lost 4.5 million tonnes, which is 41 percent of the whole fall." |
| 2:15 to 2:35 | `ai_check/reader_tests.md`, then your outside AI summary and marking | "I tested the charts with real people and fixed what they misread. [YOU: name one real misread and the fix.] I also pasted the cleaned table into [YOU: ChatGPT or Gemini] and checked its summary: [YOU: how many numbers were right or wrong]." |
| 2:35 to 2:50 | Write-up, AI-use note | "Claude, an AI assistant, helped me clean the data, write the code and tests, and draft this. I checked the figures against the original files. The code and write-up are in the public repo linked below." |

## Notes
- Say "thousand tonnes" and "percent" out loud, not symbols.
- Do not say why output changed. The data does not show causes.
- If you run long, cut the dataset pages shot first, then the tests shot.
- Final frame: the repo link on screen for 3 seconds. Add it only after the repo is public.
