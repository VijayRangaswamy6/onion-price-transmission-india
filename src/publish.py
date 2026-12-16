import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .data import ROOT

AMBER, CYAN, INK = '#ffac45', '#39e4ff', '#f4f5fc'


def figures(m, results):
    plt.rcParams.update({'axes.spines.top': False, 'axes.spines.right': False,
                         'text.color': INK, 'axes.labelcolor': INK, 'font.size': 10,
                         'axes.facecolor':'#222d40', 'figure.facecolor':'#222d40',
                         'axes.edgecolor':'#647590', 'xtick.color':'#b9c7d9',
                         'ytick.color':'#b9c7d9','grid.color':'#b9c7d9'})
    fig, ax = plt.subplots(figsize=(10, 4.1), layout='constrained')
    wb = m.loc['West Bengal']
    for col, color in [('retail', CYAN), ('wholesale', AMBER)]:
        ax.plot(wb.index, wb[col], label=col.title(), color=color, lw=2, ls='-' if col == 'retail' else '--')
    ax.set_ylabel('INR per kilogram')
    ax.set_title('West Bengal onion prices peaked in December 2019', loc='left', weight='bold')
    ax.legend(frameon=False)
    ax.grid(axis='y', alpha=.2)
    fig.savefig(ROOT/'figures/prices.png', dpi=170)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(9, 4.5), layout='constrained')
    for i, (name, row) in enumerate(results.iterrows()):
        ax.plot([row.low, row.high], [i, i], color=AMBER, lw=2)
        ax.scatter(row.current, i, color=CYAN, zorder=3)
        ax.text(1.06, i, f'{row.current:.3f}', va='center')
    ax.set_yticks(range(len(results)), results.index)
    ax.invert_yaxis()
    ax.axvline(1, color=INK, ls=':', lw=1)
    ax.set_xlim(.45, 1.14)
    ax.set_xlabel('Same-month coefficient and 95% HAC interval')
    ax.set_title('The estimate varies more across places than across lag choices', loc='left', weight='bold')
    fig.savefig(ROOT/'figures/models.png', dpi=170)
    plt.close(fig)


def dashboard(m, results):
    payload = {}
    for state, frame in m.groupby(level=0):
        rows = frame.droplevel(0).reset_index()
        rows['date'] = rows.date.dt.strftime('%Y-%m')
        payload[state] = json.loads(rows.to_json(orient='records'))
    template = (ROOT/'src/template.html').read_text(encoding='utf8')
    html = template.replace('__PRICES__', json.dumps(payload)).replace(
        '__MODELS__', results.round(6).to_json(orient='index'))
    (ROOT/'dashboard.html').write_text(html, encoding='utf8')

