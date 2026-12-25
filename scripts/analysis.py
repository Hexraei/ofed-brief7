"""Recompute every number used in charts and write-up from clean/. Run: python3 scripts/analysis.py"""
import csv, json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
YEARS = ['2014-15', '2017-18', '2018-19']
SRC = 'Source: Tamil Nadu Dept. of Economics and Statistics, tn.data.gov.in; other years: Statistical Hand Book 2022-23'
# state paddy (rice), thousand tonnes, Statistical Hand Book of Tamil Nadu 2022-23, table 4.13
HANDBOOK_PADDY = {'2014-15': 7949, '2015-16': 7375, '2016-17': 3554, '2017-18': 6638, '2018-19': 6132, '2019-20': 7265}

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
    p = prod('2018-19', 'Paddy')
    n['paddy_top10_2018-19'] = sorted(p.items(), key=lambda x: -x[1])[:10]
    n['paddy_top3_share_2018-19'] = sum(v for _, v in n['paddy_top10_2018-19'][:3]) / s[('2018-19', 'Paddy')] * 100
    n['paddy_top10_share_2018-19'] = sum(v for _, v in n['paddy_top10_2018-19']) / s[('2018-19', 'Paddy')] * 100
    n['paddy_change_pct'] = (s[('2018-19', 'Paddy')] / s[('2014-15', 'Paddy')] - 1) * 100
    a, b = prod('2014-15', 'Sugarcane'), prod('2018-19', 'Sugarcane')
    n['cane_state'] = {y: s[(y, 'Sugarcane')] for y in YEARS}
    n['cane_change'] = sorted(((k, b[k] - a[k], a[k], b[k]) for k in a), key=lambda x: x[1])
    n['cane_change_pct'] = (s[('2018-19', 'Sugarcane')] / s[('2014-15', 'Sugarcane')] - 1) * 100
    n['cane_top5_loss_share'] = sum(x[1] for x in n['cane_change'][:5]) / (s[('2018-19', 'Sugarcane')] - s[('2014-15', 'Sugarcane')]) * 100
    n['n_districts'] = {y: len(prod(y, 'Paddy')) for y in YEARS}
    n['district_sum_vs_state_pct'] = {f'{y}|{c}': sum(prod(y, c).values()) / s[(y, c)] * 100 for y in YEARS for c in sorted({r['crop'] for r in d})}
    return n

def charts(n):
    os.makedirs(f'{B}/charts', exist_ok=True)
    C, G = '#2f6f4f', '#b5651d'
    def fin(ax, fig, name):
        for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
        fig.text(0.01, 0.01, SRC, fontsize=8, color='#555')
        fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(f'{B}/charts/{name}', dpi=150); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ys = sorted(HANDBOOK_PADDY)
    ax.plot(range(len(ys)), [HANDBOOK_PADDY[y] for y in ys], color=C, lw=1.5, zorder=1)
    for i, y in enumerate(ys):
        ours = y in YEARS
        ax.plot(i, HANDBOOK_PADDY[y], 'o', ms=9, color=C if ours else 'white', mec=C, mew=2, zorder=2)
        ax.text(i + (0.28 if y == '2016-17' else 0), HANDBOOK_PADDY[y] + (-100 if y == '2016-17' else 300), f'{HANDBOOK_PADDY[y]:,}', ha='left' if y == '2016-17' else 'center', fontsize=9)
    ax.set_xticks(range(len(ys))); ax.set_xticklabels(ys); ax.set_ylim(0, 9500)
    ax.plot([], [], 'o', color=C, label='Year in the portal tables used here'); ax.plot([], [], 'o', color='white', mec=C, mew=2, label='Other years (same department, Statistical Hand Book)')
    ax.legend(frameon=False, loc='lower right')
    ax.set_ylabel('Paddy production, thousand tonnes of rice'); ax.set_xlabel('Year')
    ax.set_title('How much paddy did Tamil Nadu grow in each year?')
    fin(ax, fig, '1_paddy_state_by_year.png')
    fig, ax = plt.subplots(figsize=(7, 5))
    t2 = n['paddy_top10_2018-19'][::-1]
    st = n['paddy_state']['2018-19']
    bars = ax.barh([k for k, _ in t2], [v / 1e3 for _, v in t2], color=C)
    for b_, (_, v) in zip(bars, t2): ax.text(b_.get_width() + 8, b_.get_y() + b_.get_height() / 2, f'{v/1e3:,.0f}  ({v/st*100:.0f}% of state)', va='center', fontsize=9)
    ax.set_xlim(0, 950)
    ax.set_xlabel(f'Paddy production in 2018-19, thousand tonnes of rice (state total {st/1e3:,.0f})')
    ax.set_title('Which districts grew the most paddy in 2018-19?')
    fin(ax, fig, '2_paddy_top10_2018-19.png')
    fig, ax = plt.subplots(figsize=(8.5, 5.8))
    t3 = n['cane_change'][:10][::-1]
    bars = ax.barh([x[0] for x in t3], [-x[1] / 1e3 for x in t3], color=G)
    for b_, x in zip(bars, t3): ax.text(b_.get_width() + 40, b_.get_y() + b_.get_height() / 2, f'{x[2]/1e3:,.0f} down to {x[3]/1e3:,.0f}', va='center', fontsize=9)
    ax.set_xlim(0, 5500)
    ax.set_xlabel('Sugarcane lost, thousand tonnes of cane\n(bar = loss; label = output in 2014-15 down to 2018-19)')
    ax.set_title('Which districts lost the most sugarcane between 2014-15 and 2018-19?', fontsize=11)
    fin(ax, fig, '3_sugarcane_biggest_losses.png')

if __name__ == '__main__':
    n = compute()
    charts(n)
    os.makedirs(f'{B}/analysis', exist_ok=True)
    json.dump(n, open(f'{B}/analysis/numbers.json', 'w'), indent=1)
    print(json.dumps({k: n[k] for k in ('paddy_state', 'paddy_change_pct', 'paddy_top3_share_2018-19', 'paddy_top10_share_2018-19', 'cane_state', 'cane_change_pct', 'cane_top5_loss_share')}, indent=1))
    print('top10', n['paddy_top10_2018-19']); print('cane change', n['cane_change'][:6], n['cane_change'][-3:])
    print('worst sum/state', sorted(n['district_sum_vs_state_pct'].items(), key=lambda x: abs(x[1] - 100))[-6:])
