"""Build a compact two-state extract from the archived India Data Portal inputs."""
from pathlib import Path
import hashlib
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'prices.csv'
STATES = {19: 'West Bengal', 7: 'Delhi'}
FILES = {
    'retail': ('mocafpd-retail_price_report-st-dl-aaa.csv', '%Y-%m-%d', 1),
    'wholesale': ('mocafpd-wholesale_price-st-dl-rrr.csv', '%d-%m-%Y', 100)
}


def extract(folder):
    audit = pd.read_csv(ROOT / 'data/source_audit.csv').set_index('series')
    series = []
    for name, (filename, fmt, unit) in FILES.items():
        path = Path(folder) / filename
        if hashlib.sha256(path.read_bytes()).hexdigest() != audit.loc[name, 'sha256']:
            raise ValueError(f'Snapshot changed: {filename}')
        rows = pd.read_csv(path, usecols=['date', 'commodity', 'state_code', 'price'])
        rows = rows[rows.commodity.str.lower().str.strip().eq('onion')
                    & rows.state_code.isin(STATES)].copy()
        rows['date'] = pd.to_datetime(rows.date, format=fmt)
        rows['state'] = rows.state_code.map(STATES)
        rows = rows[rows.date.dt.year.between(2016, 2022)]
        series.append((rows.set_index(['state', 'date'], verify_integrity=True).price / unit).rename(name))
    paired = pd.concat(series, axis=1).dropna().sort_index().reset_index()
    monthly(paired)
    paired.to_csv(DATA, index=False, float_format='%.10f')


def monthly(rows, statistic='mean'):
    if rows.duplicated(['state', 'date']).any():
        raise ValueError('Duplicate observation')
    prices = rows[['retail', 'wholesale']].to_numpy()
    if not np.isfinite(prices).all() or (prices <= 0).any():
        raise ValueError('Invalid price')
    df = rows.set_index('date').sort_index()
    expected = pd.date_range('2016-01-01', '2022-12-31')
    if not df[df.state.eq('West Bengal')].index.equals(expected):
        raise ValueError('West Bengal daily coverage changed')
    if set(df.state) != set(STATES.values()):
        raise ValueError('Unexpected geography')
    groups = df.groupby(['state', pd.Grouper(freq='MS')])
    m = groups[['retail', 'wholesale']].agg(statistic)
    m['days'] = groups.size()
    dates = pd.date_range(expected[0], expected[-1], freq='MS')
    if not m.index.equals(pd.MultiIndex.from_product([sorted(STATES.values()), dates])):
        raise ValueError('Missing or unexpected month')
    m['spread'] = m.retail - m.wholesale
    for col, change in [('retail', 'dr'), ('wholesale', 'dw')]:
        m[change] = 100 * np.log(m[col]).groupby(level=0).diff()
        m[change+'1'] = m.groupby(level=0)[change].shift()
    m['dw2'] = m.groupby(level=0).dw.shift(2)
    m['month'] = m.index.get_level_values('date').month
    return m

