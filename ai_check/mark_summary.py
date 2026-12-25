"""Mark an outside AI's summary. Usage: python3 ai_check/mark_summary.py summary.txt
Every number in the text is compared with figures computed from clean/ (via analysis/numbers.json).
Numbers that match nothing are reported as UNMATCHED: check them by hand (they may be wrong or a year/label)."""
import json, re, sys, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
n = json.load(open(f'{B}/analysis/numbers.json'))
known = {}
def add(label, v): known[round(float(v), 1)] = label
for y, v in n['paddy_state'].items(): add(f'state paddy {y}', v)
for y, v in n['cane_state'].items(): add(f'state sugarcane {y}', v)
add('paddy change %', n['paddy_change_pct']); add('sugarcane change %', n['cane_change_pct'])
add('top 3 paddy share %', n['paddy_top3_share_2018-19']); add('top 10 paddy share %', n['paddy_top10_share_2018-19'])
add('top 5 cane-loss share %', n['cane_top5_loss_share'])
for k, v in n['paddy_top10_2018-19']: add(f'paddy 2018-19 {k}', v)
for k, d, a, b in n['cane_change']:
    add(f'cane loss {k}', -d); add(f'cane 2014-15 {k}', a); add(f'cane 2018-19 {k}', b)
add('paddy fall tonnes', n['paddy_state']['2014-15'] - n['paddy_state']['2018-19'])
add('sugarcane fall tonnes', n['cane_state']['2014-15'] - n['cane_state']['2018-19'])
add('top 3 paddy tonnes', sum(v for _, v in n['paddy_top10_2018-19'][:3]))
add('paddy fall 2014-15 to 2017-18', n['paddy_state']['2014-15'] - n['paddy_state']['2017-18'])
add('sugarcane fall 2014-15 to 2017-18', n['cane_state']['2014-15'] - n['cane_state']['2017-18'])
add('districts', 31)
text = open(sys.argv[1]).read()
years = set(re.findall(r'20\d\d-\d\d', text))
text_no_years = re.sub(r'20\d\d-\d\d', ' ', text)
found = re.findall(r'-?\d[\d,]*\.?\d*', text_no_years)
ok = bad = 0
for tok in found:
    s = tok.replace(',', '').rstrip('.')
    try: v = float(s)
    except ValueError: continue
    hit = known.get(round(abs(v), 1)) or known.get(round(v, 1))
    if hit: ok += 1; print(f'OK         {tok:>12}  {hit}')
    else: bad += 1; print(f'UNMATCHED  {tok:>12}  check by hand')
print(f'\n{ok} matched, {bad} unmatched. Years mentioned: {sorted(years)} (valid: 2014-15, 2017-18, 2018-19)')
