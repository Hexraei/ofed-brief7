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
    xs = [2014, 2018, 2019]  # real gaps between years kept on the axis
    v = [n['paddy_state'][y] / 1e6 for y in YEARS]
    ax.plot(xs, v, marker='o', color=C, lw=2)
    for x, y in zip(xs, v): ax.text(x, y + 0.12, f'{y:.2f}M', ha='center')
    ax.set_xticks(xs); ax.set_xticklabels(YEARS); ax.set_ylim(5, 8.7)
    ax.set_ylabel('Paddy production, million tonnes of rice'); ax.set_xlabel('Agricultural year (labels to confirm; 2015-18 not in data)')
    ax.set_title('How much paddy does Tamil Nadu grow, and is it changing?')
    fin(ax, fig, '1_paddy_state_by_year.png')
    fig, ax = plt.subplots(figsize=(7, 5))
    t = n['paddy_top10_2019-20'][::-1]
    ax.barh([k for k, _ in t], [v / 1e3 for _, v in t], color=C)
    ax.set_xlabel('Paddy production 2019-20, thousand tonnes of rice')
    ax.set_title('Which districts grow the most paddy?')
    fin(ax, fig, '2_paddy_top10_2019-20.png')
    fig, ax = plt.subplots(figsize=(8, 7.5))
    t = sorted(n['cane_change'], key=lambda x: -x[2])[:12][::-1]
    h = 0.38
    ys = range(len(t))
    ax.barh([i + h / 2 for i in ys], [x[2] / 1e6 for x in t], h, color=G, label='2014-15')
    ax.barh([i - h / 2 for i in ys], [x[3] / 1e6 for x in t], h, color=C, label='2019-20')
    ax.set_yticks(list(ys)); ax.set_yticklabels([x[0] for x in t])
    ax.set_xlabel('Sugarcane production, million tonnes of cane (12 largest districts in 2014-15)')
    ax.set_title('Which districts lost the most sugarcane?')
    ax.legend(frameon=False)
    fin(ax, fig, '3_sugarcane_2014-15_vs_2019-20.png')

if __name__ == '__main__':
    n = compute()
    charts(n)
    os.makedirs(f'{B}/analysis', exist_ok=True)
    json.dump(n, open(f'{B}/analysis/numbers.json', 'w'), indent=1)
    print(json.dumps({k: n[k] for k in ('paddy_state', 'paddy_change_pct', 'paddy_top3_share_2019-20', 'paddy_top10_share_2019-20', 'cane_state', 'cane_change_pct', 'cane_top5_loss_share')}, indent=1))
    print('top10', n['paddy_top10_2019-20']); print('cane change', n['cane_change'][:6], n['cane_change'][-3:])
    print('worst sum/state', sorted(n['district_sum_vs_state_pct'].items(), key=lambda x: abs(x[1] - 100))[-6:])
