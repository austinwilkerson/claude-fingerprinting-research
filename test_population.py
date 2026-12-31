"""Shared-universe checks, including the published sensitivity column."""
import subprocess
import sys
import unittest
from decimal import Decimal as D

from model import rows, union, validate_union


class PopulationBounds(unittest.TestCase):
    def test_required_overlap(self):
        # Of 80 and 50 in a population of 100, at least 30 must overlap.
        self.assertEqual(union(80, 50, D(".60"), 100), 100)
        with self.assertRaises(ValueError):
            union(80, 50, D(".59"), 100)

    def test_extremes(self):
        self.assertEqual(union(0, 0, 0, 0), 0)
        self.assertEqual(union(4, 6, 0, 10), 10)
        self.assertEqual(union(3, 6, D(".5"), 6), 6)
        with self.assertRaises(ValueError):
            union(4, 6, 1, 10)

    def test_bad_inputs(self):
        for args in [(-1, 2, 0, 4), (1, 2, 0, -1), (1, 2, -1, 4),
                     (2, 1, 2, 4), (1, 1, 0, D("Infinity")), (1, 1, D("NaN"), 2)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                union(*args)

    def test_restrictive_bounds(self):
        for bad in (4, 10, 13):
            with self.subTest(total=bad), self.assertRaises(ValueError):
                validate_union([5, 4, 3], bad, 9)
        validate_union([5, 4, 3], 9, 9)

    def test_sensitivity_column(self):
        # A plausible primary scenario can have an impossible secondary union.
        self.assertEqual(union(8, 8, 1, 10), 8)
        with self.assertRaises(ValueError):
            union(8, 8, D(".5"), 10)

    def test_population_is_optional(self):
        self.assertEqual(list(rows(universe=D("387.424"))), list(rows()))
        with self.assertRaisesRegex(ValueError, "high"):
            list(rows(D("338.1")))

    def test_cli_rejects_without_partial_csv(self):
        for cap in ("338.1", "NaN", "-1", "invalid"):
            result = subprocess.run([sys.executable, "model.py", "--population-m", cap],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
