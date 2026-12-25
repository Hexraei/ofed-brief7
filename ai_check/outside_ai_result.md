# Outside AI check result

- **Tool:** Gemini, the version the tool labelled "Helium" (latest), as reported by the student.
- **Date:** 2026-12-25.
- **Input:** the prompt in `2_prompt.txt` and the table in `table_for_ai.csv` from the outside AI check kit.

## Important note on how it was run
The whole zip was uploaded, so the AI had `4_answer_key.md` in the same chat. The AI said it ran Python on the table first and compared with the key afterward. This is therefore not a strictly blind test. For a blind test, start a fresh chat and paste only the prompt and the table.

## The AI's summary (153 words)
Across the 31 Tamil Nadu districts reported for 2014-15, 2017-18, and 2018-19, statewide production fell for both crops. Paddy (rice) output declined from 7,949,437 tonnes in 2014-15 to 6,638,450 tonnes in 2017-18 and 6,131,550 tonnes in 2018-19, a drop of 1,817,887 tonnes (-22.9%). Sugarcane (cane weight) fell more sharply, from 28,092,784 tonnes in 2014-15 to 17,153,978 tonnes in 2017-18 and 17,096,340 tonnes in 2018-19, a reduction of 10,996,444 tonnes (-39.1%).

In 2018-19, paddy production remained concentrated: the top three districts, Thanjavur (683,424 tonnes), Tiruvarur (656,436 tonnes), and Nagapattinam (568,135 tonnes), produced 1,907,995 tonnes, or 31.1% of the state total. The top ten districts combined accounted for 75.0%.

Five districts drove 72.5% of the statewide sugarcane decline between 2014-15 and 2018-19: Villupuram lost 4,493,453 tonnes (from 9,368,212 to 4,874,759), Cuddalore lost 1,309,607, Namakkal lost 855,437, Erode lost 755,955, and Thanjavur lost 555,830. The table provides no data on other years or causes behind these shifts.

## Marking
The AI marked all its numbers correct. I re-checked 24 figures in the summary (state totals for three years and two crops, both percentage changes, the top three paddy districts and their share, the top 10 share, Villupuram's start, end and loss, the other four losses, the top 5 share, and the tonnes lost) against `analysis/numbers.json`. All 24 match. The claims of 31 districts and three years also match.

| Check | Result |
|---|---|
| Numbers in summary that match the data | 24 of 24 |
| Wrong numbers | 0 |
| Unsupported claims (causes, other years) | 0. It says the table has no data on causes or other years |

## What it did well and what to note
- It used only the table and said what the table cannot show.
- Its summary is a little over the "about 150 words" asked for (153), which is fine.
- It did not mention that 2017-18 to 2018-19 sugarcane was nearly flat, so the whole fall happened between 2014-15 and 2017-18. This is an omission, not a mistake.
