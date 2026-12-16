import unittest
import pandas as pd
from src.data import DATA, monthly
from src.models import compare, fit, leave_one_out


class PriceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = pd.read_csv(DATA, parse_dates=['date'])
        cls.m = monthly(cls.rows)
        cls.wb = cls.m.loc['West Bengal']
        cls.result = compare(cls.m, monthly(cls.rows, 'median'))

    def test_coverage(self):
        self.assertEqual(self.m.groupby(level=0).days.sum().to_dict(),
                         {'Delhi': 2500, 'West Bengal': 2557})
        self.assertEqual(len(self.wb), 84)

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            monthly(pd.concat([self.rows, self.rows.head(1)]))

    def test_missing_date(self):
        with self.assertRaises(ValueError):
            monthly(self.rows.iloc[:-1])

    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            monthly(self.rows.assign(retail=0))

    def test_calendar_lags(self):
        for _, d in self.m.groupby(level=0):
            self.assertTrue(d.dw1.equals(d.dw.shift(1)))
            self.assertTrue(d.dw2.equals(d.dw.shift(2)))
            self.assertTrue(d.dr1.equals(d.dr.shift(1)))

    def test_unit_conversion(self):
        self.assertAlmostEqual(self.wb.iloc[0].wholesale, 18.9838709677)

    def test_reference_inference(self):
        base = self.result.loc['Baseline']
        self.assertEqual(base.n, 82)
        self.assertAlmostEqual(base.current, .91261623)
        self.assertAlmostEqual(base.low, .819376, places=5)
        self.assertAlmostEqual(base.high, 1.005857, places=5)
        self.assertAlmostEqual(base.lag_p, .697328, places=5)

    def test_sensitivity(self):
        self.assertAlmostEqual(self.result.loc['Delhi','current'], .64200574)
        self.assertAlmostEqual(self.result.loc['Retail lag','current'], .92182599)
        self.assertEqual(self.result.loc['Two wholesale lags','n'], 81)

    def test_influence(self):
        slopes = leave_one_out(fit(self.wb)[0])
        self.assertEqual(len(slopes), 82)
        self.assertTrue(slopes.between(.889, .932).all())

