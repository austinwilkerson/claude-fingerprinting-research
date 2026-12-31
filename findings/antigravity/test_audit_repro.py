"""Automated regression tests for findings/antigravity/audit_repro.py.

Verifies the corrected desktop-only S2 model (U + S - I with
max(0, U + S - D) <= I <= min(U, S)), feasible bounds, mandatory overlap,
invalid input rejection, failure of prior invalid S2 outputs, and preservation
of the separate S4 hypothetical model.
"""
from decimal import Decimal as D
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from audit_repro import (
    compute_s4_hypothetical,
    desktop_intersection_bounds,
    desktop_s2_rows,
    desktop_union,
    desktop_union_by_overlap_share,
)


class TestDesktopS2Model(unittest.TestCase):
    def test_s2_all_three_rows_exact_and_bounded(self):
        rows = desktop_s2_rows()
        self.assertEqual(len(rows), 3)

        expected = [
            # (case, D, U, S, full_contain, independence, disjoint)
            ("low", D("15"), D("0.15"), D("5.25"), D("5.25"), D("5.3475"), D("5.40")),
            ("moderate", D("30"), D("1.50"), D("19.50"), D("19.50"), D("20.025"), D("21.00")),
            ("high", D("50"), D("4.95"), D("45.00"), D("45.00"), D("45.495"), D("49.95")),
        ]

        for row, (label, d, u, s, full_c, indep, disj) in zip(rows, expected):
            self.assertEqual(row["case"], label)
            self.assertEqual(row["D"], d)
            self.assertEqual(row["U"], u)
            self.assertEqual(row["S"], s)
            self.assertTrue(row["disjoint_feasible"])
            self.assertEqual(row["union_full_containment"], full_c)
            self.assertEqual(row["union_independence"], indep)
            self.assertEqual(row["union_max_feasible"], disj)

            low_bound = max(u, s)
            high_bound = min(d, u + s)
            for val in (full_c, indep, disj):
                self.assertGreaterEqual(val, low_bound)
                self.assertLessEqual(val, high_bound)

    def test_full_containment_and_disjoint_via_overlap_share(self):
        # Overlap denominator is min(U, S) (= U here).
        for row in desktop_s2_rows():
            d, u, s = row["D"], row["U"], row["S"]
            self.assertEqual(desktop_union_by_overlap_share(d, u, s, D("1")), max(u, s))
            self.assertEqual(desktop_union_by_overlap_share(d, u, s, D("0")), u + s)

    def test_mandatory_overlap_when_sum_exceeds_D(self):
        # D = 50, U = 4.95, S = 47.00 => U + S = 51.95 > 50, so I >= 1.95 is mandatory.
        d, u, s = D("50"), D("4.95"), D("47.00")
        i_min, i_max = desktop_intersection_bounds(d, u, s)
        self.assertEqual(i_min, D("1.95"))
        self.assertEqual(i_max, D("4.95"))

        # Minimum feasible intersection hits the population cap D = 50.
        self.assertEqual(desktop_union(d, u, s, i_min), D("50.00"))
        # Full containment hits max(U, S) = 47.00.
        self.assertEqual(desktop_union(d, u, s, i_max), D("47.00"))

        # Disjoint (I = 0) or any I < 1.95 must be rejected, never silently clipped.
        with self.assertRaises(ValueError):
            desktop_union(d, u, s, D("0"))
        with self.assertRaises(ValueError):
            desktop_union(d, u, s, D("1.94"))
        with self.assertRaises(ValueError):
            desktop_union_by_overlap_share(d, u, s, D("0"))

    def test_invalid_intersections_and_impossible_inputs_rejected(self):
        # Negative intersection
        with self.assertRaises(ValueError):
            desktop_union(D("30"), D("1.50"), D("19.50"), D("-0.01"))
        # Intersection larger than min(U, S)
        with self.assertRaises(ValueError):
            desktop_union(D("30"), D("1.50"), D("19.50"), D("1.51"))
        # Component exceeding shared population D
        with self.assertRaises(ValueError):
            desktop_union(D("15"), D("16"), D("5"), D("5"))
        with self.assertRaises(ValueError):
            desktop_union(D("15"), D("1"), D("16"), D("1"))
        # Negative population or component
        with self.assertRaises(ValueError):
            desktop_union(D("-10"), D("1"), D("2"), D("0"))
        with self.assertRaises(ValueError):
            desktop_union(D("10"), D("-1"), D("2"), D("0"))
        # Overlap share outside [0, 1]
        with self.assertRaises(ValueError):
            desktop_union_by_overlap_share(D("30"), D("1.50"), D("19.50"), D("-0.1"))
        with self.assertRaises(ValueError):
            desktop_union_by_overlap_share(D("30"), D("1.50"), D("19.50"), D("1.1"))

    def test_old_invalid_s2_results_fail(self):
        # Prior buggy S2 applied flat k (0.80, 0.65, 0.55) to two components,
        # yielding unions strictly smaller than Sift alone (S).
        old_cases = [
            (D("15"), D("0.15"), D("5.25"), D("4.32")),
            (D("30"), D("1.50"), D("19.50"), D("13.65")),
            (D("50"), D("4.95"), D("45.00"), D("27.4725")),
        ]
        for d, u, s, old_union in old_cases:
            self.assertLess(old_union, max(u, s))
            implied_intersection = u + s - old_union
            self.assertGreater(implied_intersection, min(u, s))
            with self.assertRaises(ValueError):
                desktop_union(d, u, s, implied_intersection)

    def test_s4_hypothetical_model_preserved(self):
        w_s4, m_s4, total_s4 = compute_s4_hypothetical()
        self.assertEqual(w_s4, D("75.1100"))
        self.assertEqual(m_s4, D("31.122000"))
        self.assertEqual(total_s4, D("90.6710000"))


if __name__ == "__main__":
    unittest.main()
