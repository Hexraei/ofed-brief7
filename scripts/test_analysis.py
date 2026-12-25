import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analysis as A
B = A.B
d, s = A.load()
n = A.compute()

def test_31_districts_each_year_and_crop():
    for y in A.YEARS:
        for c in {r['crop'] for r in d}:
            assert len([r for r in d if r['year'] == y and r['crop'] == c]) == 31

def test_no_negative_values():
    assert all(r['production_tonnes'] >= 0 for r in d) and all(v >= 0 for v in s.values())

def test_district_sums_equal_state_totals():
    for k, v in n['district_sum_vs_state_pct'].items():
        assert abs(v - 100) < 0.01, k

def test_chart_numbers_match_raw_files():
    raw = {'2014-15': 'productionofprincipal_bydistricts_0.csv', '2017-18': 'production_of_principal_crops_by_districts_2019.csv', '2018-19': 'production_of_principal_crops_by_districts_2020.csv'}
    for y, f in raw.items():
        r = list(csv.reader(open(f'{B}/raw/{f}')))
        assert n['paddy_state'][y] == float(r[-1][2])
        assert n['cane_state'][y] == float(r[-1][22])
    r = list(csv.reader(open(f'{B}/raw/{raw["2018-19"]}')))[1:-1]
    top = sorted(((float(x[2]), x[1]) for x in r), reverse=True)[0]
    assert n['paddy_top10_2018-19'][0] == (top[1], top[0]) and top[1] == 'Thanjavur'

def test_saved_numbers_current_and_charts_exist():
    saved = json.load(open(f'{B}/analysis/numbers.json'))
    assert abs(saved['paddy_change_pct'] - n['paddy_change_pct']) < 1e-9
    for f in os.listdir(f'{B}/charts'):
        assert os.path.getsize(f'{B}/charts/{f}') > 5000
    assert len(os.listdir(f'{B}/charts')) == 3

def test_district_names_consistent_across_years():
    names = [{r['district'] for r in d if r['year'] == y} for y in A.YEARS]
    assert names[0] == names[1] == names[2]

def test_handbook_paddy_matches_portal_for_our_years():
    for y in A.YEARS:
        assert round(n['paddy_state'][y] / 1e3) == A.HANDBOOK_PADDY[y]
