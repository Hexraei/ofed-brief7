# Crop output in Tamil Nadu districts: what changed between 2014-15 and 2018-19

## What I did
I looked for a story in public crop production figures for Tamil Nadu's districts. My question was: which crops changed the most, and which districts drove the change? I used the "Production of Principal Crops by Districts" tables on the Tamil Nadu open data portal, https://tn.data.gov.in, published by the Department of Economics and Statistics. I used three tables (2014-15, SHB 2019 and SHB 2020, where SHB is the Statistical Hand Book):
- 2014-15 table: https://tn.data.gov.in/resource/production-principal-crops-districts-2014-15
- SHB 2019 table: https://tn.data.gov.in/resource/production-principal-crops-districts-shb-2019
- SHB 2020 table: https://tn.data.gov.in/resource/production-principal-crops-districts-shb-2020

Each table has 31 districts and 12 crops, with production in tonnes and each district's share of the state total. The portal pages name only the handbook year ("SHB 2019", "SHB 2020"), so I worked out the crop year by matching state totals with official figures. The "SHB 2020" table matches the 2018-19 figures in [Tamil Nadu at a Glance 2021](https://www.des.tn.gov.in/sites/default/files/2021-02/AT%20A%20GLANCE%202021%20%20Final%206.1.2021.pdf) (paddy 6,132 and sugarcane 17,096 thousand tonnes). The "SHB 2019" and 2014-15 tables match the 2017-18 and 2014-15 rows of the paddy and cereal tables in the [Statistical Hand Book 2022-23, agriculture chapter](https://www.des.tn.gov.in/sites/default/files/2025-07/4.%20AGRICULTURE.pdf). So the three years are 2014-15, 2017-18 and 2018-19. The portal tables cover only these three years. The handbook also gives paddy for the years between.

## Steps
1. I downloaded the three CSV files and kept the originals unchanged in `raw`.
2. I made cleaned copies: matching district spellings, moving the state total row out of the district rows, and making one long table with a row for each year, district and crop. Every change is in a cleaning log.
3. I checked that the district figures add up to the state totals. They do, within 0.001 percent.
4. I wrote a Python script that recalculates every number here and draws the charts, plus seven automatic tests.

## Results
1. Paddy output swings a lot, and 2018-19 was 23 percent below 2014-15. State paddy (counted as rice) was 7.95 million tonnes in 2014-15, 6.64 million in 2017-18 and 6.13 million in 2018-19. The official handbook shows the years between and after: 7.38 million in 2015-16, only 3.55 million in 2016-17, and 7.27 million in 2019-20.
2. Paddy is grown in a few districts. In 2018-19 the top 10 districts grew 75 percent of the state's paddy. Thanjavur (683,000 tonnes), Tiruvarur (656,000) and Nagapattinam (568,000) together grew 31 percent.
3. Sugarcane fell 39 percent, mostly in a few districts. State cane output went from 28.1 million tonnes in 2014-15 to 17.1 million in 2018-19. Villupuram lost 4.5 million tonnes, 41 percent of the whole fall. Five districts (Villupuram, Cuddalore, Namakkal, Erode, Thanjavur) account for 72 percent.

![How much paddy did Tamil Nadu grow in each year we have data for?](../charts/1_paddy_state_by_year.png)

*Chart 1. State paddy output for 2014-15 to 2019-20. Filled dots are the years in the portal tables used here and hollow dots are the other years, from the same department's Statistical Hand Book. The axis starts at zero.*

![Which districts grew the most paddy in 2018-19?](../charts/2_paddy_top10_2018-19.png)

*Chart 2. Labels give each district's share of the state.*

![Which districts lost the most sugarcane between 2014-15 and 2018-19?](../charts/3_sugarcane_biggest_losses.png)

*Chart 3. Each bar is the cane a district lost between 2014-15 and 2018-19, for the 10 biggest losers. Labels give output in both years, in thousand tonnes. Villupuram's loss is more than three times any other district's.*

## Advanced
**Python redo.** `scripts/analysis.py` recomputes every figure here from the cleaned files, and `analysis/comparison.md` checks them against the original files. All six published state totals matched.

**Outside AI check.** I pasted the cleaned table into Gemini (the version labelled "Helium", latest) on 2026-12-25 and asked for a 150-word summary. The prompt and table are in `ai_check/`. Its summary:

> Across the 31 Tamil Nadu districts reported for 2014-15, 2017-18, and 2018-19, statewide production fell for both crops. Paddy (rice) output declined from 7,949,437 tonnes in 2014-15 to 6,638,450 tonnes in 2017-18 and 6,131,550 tonnes in 2018-19, a drop of 1,817,887 tonnes (-22.9%). Sugarcane (cane weight) fell more sharply, from 28,092,784 tonnes in 2014-15 to 17,153,978 tonnes in 2017-18 and 17,096,340 tonnes in 2018-19, a reduction of 10,996,444 tonnes (-39.1%). In 2018-19, paddy production remained concentrated: the top three districts, Thanjavur (683,424 tonnes), Tiruvarur (656,436 tonnes), and Nagapattinam (568,135 tonnes), produced 1,907,995 tonnes, or 31.1% of the state total. The top ten districts combined accounted for 75.0%. Five districts drove 72.5% of the statewide sugarcane decline between 2014-15 and 2018-19: Villupuram lost 4,493,453 tonnes, Cuddalore 1,309,607, Namakkal 855,437, Erode 755,955, and Thanjavur 555,830. The table provides no data on other years or causes behind these shifts.

All 24 figures in it match my script's output, and it made no unsupported claims. It did not say that the sugarcane fall happened before 2017-18. The answer key was in the same chat, so this was not a blind test (`ai_check/outside_ai_result.md`).

**Known limits of the data.**
- Chart 3 ranks by tonnes lost, so large districts come first. The data shows how much changed, not why.
- Cotton is in bales and sugarcane is weight of cane, so neither compares with grain.
- In the 2018-19 table, "Other Cereals" seems to include maize already, so I did not add the two columns.

## Real test
**Plan.** Readers saw only the three charts and were asked: What is this chart telling you? Which district or year stands out? What would you want to know that it does not say? A misread is anything the data does not support. Each finding is also checked against a second source.

**Test rounds.** Tests were conducted by Sutharshan, Barathkumar and Jasper with AI assistance (they used Claude and Codex), followed by Sutharshan and Jasper for a second review. In each round small AI readers were given only the charts and the questions, and my friends reviewed what the readers said. Round 1 used 3 AI readers and round 2 used 2. My three friends agreed with the AI-assisted review and forwarded it to me, so the points below are the readers' words, which they accepted. Round 1:
- "The y-axis starts at 5.0, which exaggerates the drop."
- "Chart 1 draws a line across the missing years, which implies a trend that the data does not show."
- "Chart 3 is titled 'lost the most', but it shows the 12 largest districts only, and the title does not say so."
- "Orange and dark green are hard to tell apart for colour-blind readers."

I fixed all of these. Round 2 said the dotted line on chart 1 "implies a continuous trend", which I fixed, and that "Chart 3 ranks by absolute drop, which hides large percentage falls in smaller districts", which I list under limits (`ai_check/reader_tests.md`).

**Round 3 (retest).** Three more AI readers read the numbers correctly. Two took chart 1 as a steady fall, so I added the full series. My friends did not review this round (`ai_check/retest_results.md`).

**Second-source check.** 13 state totals match the two official publications above. District figures were not checked (`analysis/second_source_check.md`).

All three rounds were run on 2026-12-25.

## What I improved
- **Year labels.** My first labels were a year out. Matching totals with official figures fixed them across the data, charts and write-up.
- **Charts.** Titles are now questions, with a line for change over time and bars for districts. Chart 1 shows the full series. Chart 3 shows tonnes lost.
- **Data flags.** I flagged the Other Cereals issue and unit differences instead of adding or comparing figures.

## Reader feedback and what I changed
The two biggest fixes, from what the readers raised most and my friends accepted:
1. **Chart 3 was misleading.** It showed output levels under a title about losses, with two hard-to-tell colours. It is now one-colour bars of tonnes lost, with both years' output as labels.
2. **Chart 1 exaggerated the fall.** The axis started at 5 million tonnes and a line crossed missing years. It now starts at zero and shows every year from 2014-15 to 2019-20.

## What I learned and what I'd change
**What I learned**
- **Check labels against an official source.** The portal gave no crop year, and my first guess was a year out. Matching state totals with an official publication found it.
- **Matching tables takes longer than charting them.** Names and spellings differed between tables.
- **Units and scale change the story.** Cotton is in bales and cane is weight of cane. Choosing only two years made paddy look like it fell steadily, but the full series shows big swings.
- **AI helps, but each claim needs checking.** An AI-style summary got basic facts wrong, such as the number of districts.
- **Readers see faults the author cannot.** The reviews found problems I had stopped noticing.

**What I would change.** I would add land area to tell whether output fell because less was planted or yields dropped, and study my own district in detail.

## AI-use note
I used Claude for the overall work: cleaning the data, writing the Python scripts and tests, drawing the charts and drafting this write-up. I used Gemini as the external AI for the outside summary check. My teammates used Claude and Codex to review the 3 + 2 tests. Small Claude models also acted as the chart readers in the test rounds. The voice in the demo video is AI generated (Kokoro). All figures come from the script that reads the cleaned files, and I compared them with the numbers printed in the original files.
