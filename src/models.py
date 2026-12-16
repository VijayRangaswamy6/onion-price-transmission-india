"""Monthly change models and diagnostic checks."""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.diagnostic import acorr_breusch_godfrey
from statsmodels.stats.stattools import durbin_watson

BASE = 'dr ~ dw + dw1 + C(month)'


def fit(df, formula=BASE, bandwidth=3):
    ols = smf.ols(formula, data=df).fit()
    robust = ols.get_robustcov_results(cov_type='HAC', maxlags=bandwidth,
                                      use_correction=True, use_t=True)
    i = ols.model.exog_names.index('dw')
    lo, hi = robust.conf_int()[i]
    return ols, dict(n=int(ols.nobs), current=ols.params.dw, low=lo, high=hi,
                     lag=ols.params.dw1, lag_p=robust.pvalues[ols.model.exog_names.index('dw1')],
                     adj_r2=ols.rsquared_adj, dw_stat=durbin_watson(ols.resid),
                     bg3_p=acorr_breusch_godfrey(ols, nlags=3)[1])


def compare(m, medians):
    wb = m.loc['West Bengal']
    specs = [
        ('Baseline', wb, BASE, 3),
        ('HAC 6', wb, BASE, 6), ('HAC 12', wb, BASE, 12),
        ('No seasonality', wb, 'dr ~ dw + dw1', 3),
        ('Two wholesale lags', wb, BASE+' + dw2', 3),
        ('Retail lag', wb, BASE+' + dr1', 3),
        ('Monthly medians', medians.loc['West Bengal'], BASE, 3),
        ('Before 2019', wb.loc[:'2018'], BASE, 3),
        ('Delhi', m.loc['Delhi'], BASE, 3)]
    return pd.DataFrame({name: fit(frame, formula, bw)[1]
                         for name, frame, formula, bw in specs}).T


def leave_one_out(model):
    # Omit a fitted row, keeping calendar lags fixed for the other months.
    x, y = model.model.exog, model.model.endog
    j = model.model.exog_names.index('dw')
    values = [np.linalg.lstsq(np.delete(x, i, 0), np.delete(y, i), rcond=None)[0][j]
              for i in range(len(y))]
    return pd.Series(values, index=model.model.data.row_labels, name='current')

