import unittest
from sales import analyze, report

ROW = dict(date="2026-02-01", city="Nellore", product="Mouse", units="2", price="500", cost="300")


class SalesTests(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(analyze([ROW, ROW])["Month"]["2026-02"], [2000, 800])

    def test_city(self):
        self.assertEqual(analyze([ROW, dict(ROW, city="Chennai")], "nellore")["Product"]["Mouse"], [1000, 400])

    def test_bad_quantity(self):
        with self.assertRaisesRegex(ValueError, "row 2"):
            analyze([dict(ROW, units="-1")])

    def test_zero_revenue(self):
        self.assertIn("N/A", report(analyze([dict(ROW, price="0")])))

    def test_escape(self):
        self.assertIn("&lt;b&gt;", report(analyze([dict(ROW, product="<b>")])))
