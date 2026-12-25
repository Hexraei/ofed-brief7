"""Recompute every number used in charts and write-up from clean/. Run: python3 scripts/analysis.py"""
import csv, json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
YEARS = ['2014-15', '2018-19', '2019-20']
SRC = 'Source: Tamil Nadu Dept. of Economics and Statistics, tn.data.gov.in'

def load():
    d = [dict(r, production_tonnes=float(r['production_tonnes'])) for r in csv.DictReader(open(f'{B}/clean/district_crop_long.csv'))]
    s = {(r['year'], r['crop']): float(r['production_tonnes']) for r in csv.DictReader(open(f'{B}/clean/state_totals.csv'))}
    return d, s

def compute():
    d, s = load()
    prod = lambda y, c: {r['district']: r['production_tonnes'] for r in d if r['year'] == y and r['crop'] == c}
    n = {}
    n['paddy_state'] = {y: s[(y, 'Paddy')] for y in YEARS}
    n['paddy_district_sum'] = {y: sum(prod(y, 'Paddy').values()) for y in YEARS}
    p = prod('2019-20', 'Paddy')
    n['paddy_top10_2019-20'] = sorted(p.items(), key=lambda x: -x[1])[:10]
    n['paddy_top3_share_2019-20'] = sum(v for _, v in n['paddy_top10_2019-20'][:3]) / s[('2019-20', 'Paddy')] * 100
    n['paddy_top10_share_2019-20'] = sum(v for _, v in n['paddy_top10_2019-20']) / s[('2019-20', 'Paddy')] * 100
    n['paddy_change_pct'] = (s[('2019-20', 'Paddy')] / s[('2014-15', 'Paddy')] - 1) * 100
    a, b = prod('2014-15', 'Sugarcane'), prod('2019-20', 'Sugarcane')
    n['cane_state'] = {y: s[(y, 'Sugarcane')] for y in YEARS}
    n['cane_change'] = sorted(((k, b[k] - a[k], a[k], b[k]) for k in a), key=lambda x: x[1])
    n['cane_change_pct'] = (s[('2019-20', 'Sugarcane')] / s[('2014-15', 'Sugarcane')] - 1) * 100
    n['cane_top5_loss_share'] = sum(x[1] for x in n['cane_change'][:5]) / (s[('2019-20', 'Sugarcane')] - s[('2014-15', 'Sugarcane')]) * 100
    n['n_districts'] = {y: len(prod(y, 'Paddy')) for y in YEARS}
    n['district_sum_vs_state_pct'] = {f'{y}|{c}': sum(prod(y, c).values()) / s[(y, c)] * 100 for y in YEARS for c in {r['crop'] for r in d}}
    return n

def charts(n):
    os.makedirs(f'{B}/charts', exist_ok=True)
    C, G = '#2f6f4f', '#b5651d'
    def fin(ax, fig, name):
        for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
        fig.text(0.01, 0.01, SRC, fontsize=8, color='#555')
        fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(f'{B}/charts/{name}', dpi=150); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    xs = [2014, 2018, 2019]
    v = [n['paddy_state'][y] / 1e3 for y in YEARS]
    ax.plot(xs[1:], v[1:], color=C, lw=2)
    ax.plot(xs, v, 'o', color=C, ms=8)
    for x, y in zip(xs, v): ax.text(x, y + 150, f'{y:,.0f}', ha='center')
    ax.text(2016, 5200, 'no data for 2015-16 to 2017-18 (no line drawn)', ha='center', color='#555', fontsize=9)
    ax.set_xticks(xs); ax.set_xticklabels(YEARS); ax.set_ylim(0, 9500)
    ax.set_ylabel('Paddy production, thousand tonnes of rice'); ax.set_xlabel('Year')
    ax.set_title('How much paddy did Tamil Nadu grow in each year we have data for?')
    fin(ax, fig, '1_paddy_state_by_year.png')
    fig, ax = plt.subplots(figsize=(7, 5))
    t2 = n['paddy_top10_2019-20'][::-1]
    st = n['paddy_state']['2019-20']
    bars = ax.barh([k for k, _ in t2], [v / 1e3 for _, v in t2], color=C)
    for b_, (_, v) in zip(bars, t2): ax.text(b_.get_width() + 8, b_.get_y() + b_.get_height() / 2, f'{v/1e3:,.0f}  ({v/st*100:.0f}% of state)', va='center', fontsize=9)
    ax.set_xlim(0, 950)
    ax.set_xlabel('Paddy production in 2019-20, thousand tonnes of rice')
    ax.set_title('Which districts grew the most paddy in 2019-20?')
    fin(ax, fig, '2_paddy_top10_2019-20.png')
    fig, ax = plt.subplots(figsize=(8, 5.5))
    t3 = n['cane_change'][:10][::-1]
    bars = ax.barh([x[0] for x in t3], [-x[1] / 1e3 for x in t3], color=G)
    for b_, x in zip(bars, t3): ax.text(b_.get_width() + 40, b_.get_y() + b_.get_height() / 2, f'{x[2]/1e3:,.0f} to {x[3]/1e3:,.0f}', va='center', fontsize=9)
    ax.set_xlim(0, 5500)
    ax.set_xlabel('Sugarcane lost, thousand tonnes of cane (labels: output 2014-15 to 2019-20)')
    ax.set_title('Which districts lost the most sugarcane between 2014-15 and 2019-20?', fontsize=11)
    fin(ax, fig, '3_sugarcane_biggest_losses.png')

if __name__ == '__main__':
    n = compute()
    charts(n)
    os.makedirs(f'{B}/analysis', exist_ok=True)
    json.dump(n, open(f'{B}/analysis/numbers.json', 'w'), indent=1)
    print(json.dumps({k: n[k] for k in ('paddy_state', 'paddy_change_pct', 'paddy_top3_share_2019-20', 'paddy_top10_share_2019-20', 'cane_state', 'cane_change_pct', 'cane_top5_loss_share')}, indent=1))
    print('top10', n['paddy_top10_2019-20']); print('cane change', n['cane_change'][:6], n['cane_change'][-3:])
    print('worst sum/state', sorted(n['district_sum_vs_state_pct'].items(), key=lambda x: abs(x[1] - 100))[-6:])
