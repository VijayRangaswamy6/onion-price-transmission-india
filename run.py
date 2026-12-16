"""Regenerate all tables, plots and the offline explorer."""
import argparse
import pandas as pd
from src.data import ROOT, DATA, extract, monthly
from src.models import fit, compare, leave_one_out
from src.publish import figures, dashboard


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', help='Folder containing the two original state CSV snapshots')
    args = parser.parse_args()
    if args.raw:
        extract(args.raw)
    for name in ['results', 'figures']:
        (ROOT/name).mkdir(exist_ok=True)
    rows = pd.read_csv(DATA, parse_dates=['date'])
    m = monthly(rows)
    results = compare(m, monthly(rows, 'median'))
    model, _ = fit(m.loc['West Bengal'])
    m.to_csv(ROOT/'results/monthly.csv')
    results.to_csv(ROOT/'results/models.csv', index_label='model')
    leave_one_out(model).to_csv(ROOT/'results/influence.csv')
    figures(m, results)
    dashboard(m, results)
    print(results[['current', 'low', 'high', 'bg3_p']].round(4))


if __name__ == '__main__':
    main()

