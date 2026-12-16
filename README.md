# How closely do retail onion prices follow wholesale prices?

**West Bengal, India · 2016–2022 · Vijay Rangaswamy**

A 1% monthly rise in wholesale onion prices was associated with a **0.91% rise in retail prices in the same month**. The estimate for the following month was close to zero. Delhi showed a smaller same-month association, so a single national estimate would hide an important difference.

![West Bengal retail and wholesale prices](figures/prices.png)

## Explore the findings

- Open [Dusk Explorer](dashboard.html) locally in a browser. It works offline. Select a market, year or month to inspect prices and spreads. The model panel uses its own labelled sample.
- Read the [research report](reports/analysis.md) for interpretation, sensitivity checks and limitations.
- Walk through [analysis.ipynb](analysis.ipynb) for the calculations, or inspect [model estimates](results/models.csv) directly.

Choose **Spread** to inspect the retail minus wholesale difference. Move the slider to compare a month with the preceding calendar month. Green and red indicate direction, without implying a change is good or bad. The model selector is independent of the chart year.

See the [Dusk Explorer style guide](STYLE.md) for the design conventions.

## Reproduce the study

Tested with Python 3.11.5 on Windows. From the extracted repository root, run the following in a Python 3.11 environment.

```sh
python -m pip install -r requirements.txt
python run.py
python -m unittest discover -s tests -v
```

The command rebuilds the monthly panel, nine model comparisons, deletion diagnostics, both figures and the dashboard. The written interpretation and notebook are fixed to this snapshot. To rerun the notebook, install JupyterLab separately and use the same environment.

For an optional dashboard logic check with Node.js, run `node tests/dashboard.cjs` from the same folder. It checks the generated HTML with simulated controls.

## Data and methods

The Department of Consumer Affairs price series came from the [India Data Portal Price Monitoring package](https://ckandev.indiadataportal.com/api/3/action/package_show?id=price-monitoring). The local extract includes 5,057 matched state-days. See [source notes](data/SOURCE_AND_LICENSE.md) for provenance and units. The original package designates the [Open Data Commons Attribution License](https://opendatacommons.org/licenses/by/1-0/).

- [Data preparation](src/data.py) checks dates and keys, aggregates matched days and computes percentage log changes within each market.
- [Models](src/models.py) compare lag specifications, seasonal controls, time windows, alternative monthly summaries and HAC bandwidths.
- [Publishing](src/publish.py) builds the charts and embeds the results into a self-contained HTML file.

To reconstruct the compact extract from the original state-level snapshots, use `python run.py --raw "path/to/raw"`. This checks both SHA-256 hashes before replacing the extract. The national wholesale file is unnecessary.

![Current wholesale price coefficients and uncertainty](figures/models.png)

