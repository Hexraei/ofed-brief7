# Crop output in Tamil Nadu districts: what changed between 2014-15 and 2019-20

## What I did
I looked for a story in the public crop production figures for Tamil Nadu's districts. The question I asked was: which crops changed the most, and which districts drove the change? I used the "Production of Principal Crops by Districts" tables on the Tamil Nadu open data portal, https://tn.data.gov.in, published by the Department of Economics and Statistics. I used three tables: the 2014-15 table, the one from the 2019 Statistical Hand Book and the one from the 2020 Statistical Hand Book. The dataset pages are:
- 2014-15 table: https://tn.data.gov.in/resource/production-principal-crops-districts-2014-15
- SHB 2019 table: https://tn.data.gov.in/resource/production-principal-crops-districts-shb-2019
- SHB 2020 table: https://tn.data.gov.in/resource/production-principal-crops-districts-shb-2020

Each table has 31 districts and 12 crops, with production in tonnes and each district's share of the state total. I treated the three tables as 2014-15, 2018-19 and 2019-20. [TO FILL: the portal pages give only the handbook year ("SHB 2019", "SHB 2020"), the publish date (SHB 2020 page: 09/08/2021) and no crop year. Find the crop year each table covers in the handbook itself, and fix the labels here and in the charts if they differ from 2018-19 and 2019-20.] Only three years are in the data, so I cannot say anything about the years in between.

## Steps
1. I downloaded the three CSV files and kept the originals unchanged in a folder called `raw`.
2. I made cleaned copies. I made four district spellings match across the years. I moved the state total row away from the district rows. I shortened the column names and turned each table into one long table with a row for each year, district and crop. I wrote every change in a cleaning log.
3. I checked that the district figures add up to the state totals. They do, within 0.001 percent.
4. I wrote a Python script that recalculates every number in this write-up and draws the three charts.
5. I wrote six automatic tests. They check district counts, negative values, district sums against state totals, district names and chart numbers against the raw files.

## Results
Three findings came out of the data.

1. Paddy output fell 23 percent. State paddy (counted as rice) went from 7.95 million tonnes in 2014-15 to 6.64 million in 2018-19 and 6.13 million in 2019-20.
2. Paddy is grown in a few districts. In 2019-20 the top 10 districts grew 75 percent of the state's paddy. Thanjavur (683,000 tonnes), Tiruvarur (656,000) and Nagapattinam (568,000) together grew 31 percent.
3. Sugarcane fell 39 percent, mostly in a few districts. State cane output went from 28.1 million tonnes in 2014-15 to 17.1 million in 2019-20. Villupuram lost 4.5 million tonnes, which is 41 percent of the whole fall. Villupuram, Cuddalore, Namakkal, Erode and Thanjavur together account for 72 percent of it.

![How much paddy did Tamil Nadu grow in each year we have data for?](../charts/1_paddy_state_by_year.png)

*Chart 1. State paddy output fell between each pair of years with data. The axis starts at zero. No line joins 2014-15 to 2018-19 because the three years in between are missing.*

![Which districts grew the most paddy in 2019-20?](../charts/2_paddy_top10_2019-20.png)

*Chart 2. The delta-region districts of Thanjavur, Tiruvarur and Nagapattinam lead, followed by Cuddalore and Villupuram. Labels give each district's share of the state. The top 10 grow three quarters of the state's paddy.*

![Which districts lost the most sugarcane between 2014-15 and 2019-20?](../charts/3_sugarcane_biggest_losses.png)

*Chart 3. Each bar is how much cane a district lost between 2014-15 and 2019-20, for the 10 districts with the biggest losses. The labels give the output in 2014-15 and 2019-20 in thousand tonnes. Villupuram's loss is more than three times any other district's. The chart ranks by tonnes, so small districts with a large percentage fall, such as Thanjavur at about 55 percent, rank lower.*

## Advanced
**Python redo.** `scripts/analysis.py` recomputes every figure used here from the cleaned files. `analysis/comparison.md` compares those figures with the numbers printed in the original files. All six published state totals for paddy and sugarcane matched.

**Outside AI check.** I will paste the cleaned table into an AI tool that I did not use for this project, ask for a 150-word summary, and mark each number in it. The prompt is in `ai_check/prompt_for_outside_ai.md` and the table is in `ai_check/table_for_ai.csv`.

[TO FILL: paste the outside AI's 150-word summary here. Say which tool and date you used.]

[TO FILL: list each number in that summary and mark it correct or wrong against `analysis/numbers.json`, with the real figure.]

[TO FILL: one or two sentences on the kinds of mistakes the AI made, if any.]

**Known limits of the data.**
- Chart 3 ranks districts by tonnes lost, which puts large districts first. The data shows how much changed and not why. Rainfall, water supply, prices and mill closures would need other sources.
- Cotton is counted in bales of 170 kg of lint and sugarcane is the weight of cane, so neither compares directly with grain.
- In the 2019-20 table, "Other Cereals" seems to include maize already. Adding the two columns would count maize twice, so I did not add them.

## Real test
This part is for people outside my class and has not been done yet.

**Plan.** I will show the three charts, without my write-up, to 3 people outside my class. I will give each person the chart title and 30 seconds, then ask:
1. What do you think this chart is telling you?
2. Which district or year stands out to you?
3. What would you want to know that the chart does not say?

I count it as a misread if the person says something the data does not support. Examples are saying paddy rose, reading chart 3 as total cane for the state and not for each district, or reading the cut axis in chart 1 as a fall to nearly zero. I will write down each misread word for word.

**Second source for each finding.** Before I trust a finding I will check it against another source: the paddy trend against the state's Season and Crop Report, the sugarcane fall against sugar mill crushing figures, and the district shares against the same handbook's district pages.

**Test rounds (done).** Tests were conducted by Sutharshan, Barathkumar and Jasper with AI assistance, followed by Sutharshan and Jasper for a second review. In each round, small AI readers were given only the three charts and the questions above, and my friends reviewed what the readers said. The first round used 3 AI readers and the second used 2 after I fixed the charts. The full list of faults and fixes is in `ai_check/reader_tests.md`.

Misreads and faults found in round 1, each fixed before round 2:
- The chart 1 axis started at 5 million tonnes, which made the fall look bigger.
- A line on chart 1 crossed the years with no data, which looked like a trend.
- Chart 3 showed output levels under a title about losses.
- Chart 3 used two colours that are hard to tell apart for some readers.
- Charts 1 and 2 used different units, and the titles did not name the crop.

Round 2 found two small faults, a leftover line across the gap on chart 1 and a missing year in the chart 2 title, which I also fixed.

[TO FILL: date of each round, and anything the friends added or disagreed with in their own words.]

## What I improved
From my own checks before any people test, I made these changes:
- I gave each chart a title that is the question it answers, used a line for change over time and bars for districts, and added a note about the cut axis on chart 1.
- I flagged the Other Cereals issue and the unit differences instead of adding or comparing figures.
- I fixed a mistake in one test.
- I fixed every fault found in the two test rounds above, such as the chart 1 axis, the line across missing years and the chart 3 design.

After the people test I will list any further changes from later feedback.

[TO FILL: each change made after the 3-person test, matched to the misread it fixes.]

[TO FILL: results of retesting the fixed charts with 2 more people: what they understood and what they still misread.]

## Reader feedback and what I changed
[TO FILL: ask a classmate or mentor to read the whole write-up and name the two biggest fixes. Write their two fixes here, with their name or role.]

[TO FILL: what I changed for each of the two fixes.]

## What I learned and what I'd change
What I learned from the data work: the three tables use different column names and spellings, so matching them took more time than the charts. Checking one table against another showed that the 2019-20 "Other Cereals" column means something different from the same column in other years.

What I would change: I would look for the years between 2014-15 and 2018-19, add land area so I can tell whether paddy and sugarcane fell because less was planted or because yields dropped, and look at my own district in detail.

[TO FILL: add one or two lines on what you learned from showing the charts to people.]

## AI-use note
Claude, an AI assistant, helped me with this project. It helped clean the data, write the Python scripts and tests, draw the charts, and draft this write-up. I [TO FILL: say what you checked or changed yourself, for example that you ran the scripts and read the charts]. All figures come from the script that reads the cleaned files, and I compared them with the numbers printed in the original files. Claude also wrote a practice summary in `ai_check/ai_summary.md` to test the checking method. That is a practice file only. The real AI check is the one under "Advanced", which uses an outside tool.
