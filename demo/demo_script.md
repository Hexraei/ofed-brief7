# Demo video script (about 2:40)

Spoken text of the video, except section 8, which was reworded after the video was made. The voice is Kokoro (AI generated, voice "af_heart"). The video is built from real files and real command output, with a real screenshot of the portal page. It is not a live screen recording. If you record your own, keep the same order and use your own words where you can.

Before recording your own version: fill the [TO FILL] gaps in the write-up, open the three charts, the cleaning log and the write-up in tabs, and close anything private.

## 1. Title (0:00)
This is my project for brief seven. I started with a simple question. Which crops changed the most in Tamil Nadu, and which districts were behind it?

## 2. The data, on the portal page
The numbers come from the Tamil Nadu open data portal, from the Department of Economics and Statistics. I used three tables. Each one has 31 districts and 12 crops. The portal doesn't say which year each table covers, so I matched the state totals against two official publications. That showed my tables are 2014-15, 2017-18 and 2018-19. My first guess was a year out.

## 3. Cleaning, in the terminal
The original files stay untouched in a folder called raw. In clean, I made the district spellings match, moved the state total row out of the district rows, and wrote down every change in a log. The log also lists things I did not change. In the 2018-19 table, for example, the Other Cereals column already seems to include maize, so I never add the two together.

## 4. Code and tests, in the terminal
One script recalculates every number and draws the charts. Seven tests check things like district counts, negative values, and whether the districts add up to the state totals. They all pass.

## 5. Chart 1
Here is paddy for the whole state. It was about 7.9 million tonnes in 2014-15 and 6.1 million in 2018-19, which is 23 percent lower. But the official handbook has the years in between, and they swing a lot. 2016-17 fell to 3.6 million tonnes, and 2019-20 was back up at 7.3 million. So I don't call this a steady fall.

## 6. Chart 2
Paddy comes from a few districts. In 2018-19, Thanjavur, Tiruvarur and Nagapattinam grew almost a third of it. The top ten grew three quarters.

## 7. Chart 3
Sugarcane fell 39 percent between 2014-15 and 2018-19. Villupuram alone lost about 4.5 million tonnes, which is 41 percent of the whole fall. Five districts make up 72 percent of it. Most of the drop came before 2017-18.

## 8. Testing the charts and the AI check
My friends Sutharshan, Barathkumar and Jasper reviewed the charts, and each used Claude or Codex to turn their review into suggestions for me. After I fixed the charts, Sutharshan and Jasper reviewed them again. The biggest complaints were that chart one started at five million, and that chart three showed output levels under a title about losses. I fixed both. Then I pasted the table into Gemini and checked its summary. All 24 numbers were right, but the answer key was in the same chat, so it wasn't a blind test.

## 9. Close
I used Claude for the overall work, Gemini as the outside AI, and this voice is AI generated too. Everything is in the public repo, including the limits of the data. Thanks for watching.
