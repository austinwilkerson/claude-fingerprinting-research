"""Scenario arithmetic in millions."""
import csv
import sys
from decimal import Decimal
from pathlib import Path


def union(web, mobile, overlap, universe=None):
    if not 0 <= overlap <= 1 or mobile * overlap > web:
        raise ValueError("Impossible intersection")
    result = web + mobile * (1 - overlap)
    if universe is not None:
        if universe < max(web, mobile) or result > universe:
            raise ValueError("Union exceeds common universe cap")
    return result


def rows():
    yield ["case", "umber_M", "narrow_M", "broad_M", "broad_50pct_overlap_M"]
    with Path(__file__).with_name("assumptions.csv").open() as stream:
        for label, *values in list(csv.reader(stream))[1:]:
            d, u, s, g, a, i, k, w, m, p = map(Decimal, values)
            if min(d, g, a, i, w, m) < 0 or not all(0 <= x <= 1 for x in (u, s, k)):
                raise ValueError(label)
            groups = [d*u, d*s, g, a, i]
            narrow = sum(groups)*k
            if narrow < max(groups):
                raise ValueError("Union smaller than a component")
            yield [label, d*u, narrow, union(w, m, p), w+m/2]


if __name__ == "__main__":
    csv.writer(sys.stdout, lineterminator="\n").writerows(rows())
