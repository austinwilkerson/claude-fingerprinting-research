import csv
import unittest
from decimal import Decimal as D, ROUND_HALF_UP
from model import rows, union


class Audit(unittest.TestCase):
    def test_snapshot(self):
        with open("results.csv") as stream:
            self.assertEqual(list(csv.reader(stream)), [list(map(str, r)) for r in rows()])

    def test_display(self):
        data = list(rows())[1:]
        self.assertEqual([[str(n.quantize(D(".01"), rounding=ROUND_HALF_UP))
                           for n in r[2:4]] for r in data],
                         [["12.19", "178.71"], ["41.13", "293.72"], ["86.87", "387.42"]])
        self.assertEqual(D("44.4") - data[1][2], D("3.2745"))

    def test_overlap(self):
        w, m = D("197.43"), D("148.14")
        for rate, expected in zip(["0", ".35", ".5", ".65", "1"],
                                  ["345.57", "293.721", "271.5", "249.279", "197.43"]):
            self.assertEqual(union(w, m, D(rate)), D(expected))
        with self.assertRaises(ValueError):
            union(m, w, 1)

    def test_universe_cap(self):
        # Broad Moderate fits within First Page Sage deduplicated MAU (338.1M)
        self.assertEqual(union(D("197.43"), D("148.14"), D(".35"), universe=D("338.1")), D("293.721"))
        # Broad High (387.424M) exceeds 338.1M by 49.324M under a 1:1 cap
        self.assertEqual(union(D("247"), D("175.53"), D(".20")), D("387.424"))
        with self.assertRaises(ValueError):
            union(D("247"), D("175.53"), D(".20"), universe=D("338.1"))
