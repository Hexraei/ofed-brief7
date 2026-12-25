# OfEd Brief 7: Find the story in your district's public data

Data: Tamil Nadu "Production of Principal Crops by Districts" (tn.data.gov.in), three tables. Year labels 2014-15, 2017-18 and 2018-19 were worked out by matching state totals with official Tamil Nadu figures (see the write-up), because the portal pages give no crop year. Demo video: https://youtu.be/E8vHLFS4Vrw

| Path | What it is |
|---|---|
| `raw/` | The three original CSVs, untouched copies from Downloads |
| `clean/district_crop_long.csv` | Cleaned data: one row per year, district, crop (1,116 rows) |
| `clean/state_totals.csv` | State total rows, kept apart from districts |
| `clean/cleaning_log.csv` | Every cleaning change, plus flagged data problems |
| `charts/` | Three PNG charts used in the write-up |
| `ai_check/ai_summary.md` | Practice summary written by Claude to test the checking method (AI-generated) |
| `ai_check/ai_check.csv` | Each claim in the practice summary marked correct, wrong or unsupported, with the real figure |
| `ai_check/mark_summary.py` | Checks every number in an outside AI summary against the real figures (python3 ai_check/mark_summary.py summary.txt) |
| `ai_check/outside_ai_result.md` | Gemini's 150-word summary of the table, with every number checked (24 of 24 correct) |
| `ai_check/retest_results.md` | Round 3 retest with 3 AI readers on the final charts, faults found and fixes |
| `ai_check/reader_tests.md` | Chart test rounds (read by my friends Sutharshan, Barathkumar and Jasper, then Sutharshan and Jasper again; suggestions written up with Claude or Codex): faults found and how each was fixed |
| `ai_check/prompt_for_outside_ai.md` | Ready-to-paste prompt for the real outside AI check |
| `ai_check/table_for_ai.csv` | Small cleaned table to paste after the prompt |
| `scripts/clean.py` | Builds `clean/` from `raw/` |
| `scripts/analysis.py` | Recomputes every number, redraws the charts, writes `analysis/numbers.json` |
| `scripts/test_analysis.py` | Six checks (run: `python3 -m pytest -q scripts/test_analysis.py`) |
| `analysis/numbers.json` | Every figure used in the charts and write-up |
| `analysis/second_source_check.md` | State totals checked against two official publications (13 of 13 match); also confirms the year labels |
| `analysis/comparison.md` | Raw-file figures against script figures; all matched |
| `demo/demo_script.md` | Spoken script for the 2:55 demo video (AI voice, Kokoro). The video file `demo/brief7_demo.mp4` is kept out of git |
| `writeup/brief7_writeup.md` | Write-up under the 9 OfEd headings. Parts marked [TO FILL] need the real people tests, outside AI check and links |

Run order: `scripts/clean.py`, then `scripts/analysis.py`, then the tests.
