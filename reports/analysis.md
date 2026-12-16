# Retail and wholesale onion prices in West Bengal

**Vijay Rangaswamy · January 2016 to December 2022**

## What changed at the retail counter?

When the monthly wholesale price rose by 1%, the retail price rose by about 0.91% in the same month on average, conditional on the previous wholesale change and calendar month. The 95% interval of 0.819 to 1.006 includes a one-for-one response. These data cannot establish whether wholesalers led retailers within a month or both reacted to the same supply shock.

![Price series](../figures/prices.png)

West Bengal retail prices averaged ₹29.18/kg across the 84 monthly means, against ₹24.06/kg wholesale. The average ₹5.11/kg difference comes from unrounded prices. It can reflect transport, spoilage, timing and other costs. It does not measure retailer profit. December 2019 was the highest retail month. A single peak could dominate a small study, so we also examined the sensitivity of the estimate to individual months.

## Building a comparable series

The original coverage audit selected West Bengal for its consistently high reporting coverage. All 2,557 calendar dates have both prices. Delhi contributes 2,500 paired dates across the same 84 months. Missing Delhi days could affect the comparison. The series are nominal, and neither market represents all of India.

Each monthly price is the arithmetic mean over matched dates. For each market we compute 100 times the change in the natural logarithm of each monthly price. The regression relates the retail change to an intercept, the current wholesale change, its one-month lag and eleven calendar-month indicators. Differencing and lagging leave 82 observations and 14 parameters. We use small-sample corrected Newey–West standard errors with three lags and t-based intervals.

## How much does the model matter?

| Specification | Same-month estimate | 95% interval | Adjusted R² |
|---|---:|---:|---:|
| West Bengal baseline | 0.913 | 0.819–1.006 | 0.901 |
| Add prior retail change | 0.922 | 0.845–0.999 | 0.908 |
| Use monthly medians | 0.844 | 0.711–0.977 | 0.862 |
| Restrict to 2016–2018 | 0.838 | 0.678–0.998 | 0.833 |
| Delhi comparison | 0.642 | 0.502–0.782 | 0.797 |

![Sensitivity checks](../figures/models.png)

**Timing.** The baseline lag coefficient was −0.020 (p = 0.697). Adding the prior retail change moved it to 0.240 (p = 0.125). The evidence for an additional delayed effect is inconclusive. Delhi's one-month estimate was 0.131 (p = 0.017), an exploratory result. We have not tested the difference between the markets directly.

**Residual dependence.** The three-lag Breusch–Godfrey test flagged serial dependence in the baseline (p = 0.0046). HAC adjusts uncertainty but leaves the fitted residuals unchanged. Adding the prior retail change moved the diagnostic p-value to 0.0796. This weakens the evidence of dependence without establishing independence. The lagged outcome may itself be correlated with errors, so the comparison is a sensitivity check.

**Influence.** Omitting each regression row in turn gave estimates from 0.889 to 0.931. This exercise holds the other rows and their historical lags fixed. It tests the influence of single fitted observations, not a prolonged supply shock.

## Practical interpretation

For a price-monitoring team, the strongest signal here is concurrent movement. A monthly wholesale reading can provide context for a retail jump. The study has no out-of-sample forecast test, and same-month wholesale data may arrive too late for advance warning. A useful follow-up would compare lag-only forecasts against a seasonal benchmark using rolling test windows.

