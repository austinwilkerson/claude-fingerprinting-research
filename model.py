"""Scenario arithmetic in millions."""
import argparse
import csv
import sys
from decimal import Decimal
from pathlib import Path


def validate_union(groups, total, population=None):
    """Check necessary union bounds for counts in one shared population."""
    counts = (*groups, total) if population is None else (*groups, total, population)
    if any(not Decimal(x).is_finite() or x < 0 for x in counts):
        raise ValueError("Counts must be finite and nonnegative")
    if not max(groups) <= total <= sum(groups):
        raise ValueError("Union outside component bounds")
    if population is not None and total > population:
        raise ValueError("Union exceeds shared population")


def union(web, mobile, overlap, universe=None):
    """Overlap is a fraction of mobile. All counts share a unit and window."""
    if not all(Decimal(x).is_finite() for x in (web, mobile, overlap)):
        raise ValueError("Expected finite counts and overlap")
    if universe is not None and not Decimal(universe).is_finite():
        raise ValueError("Expected finite universe")
    if not 0 <= overlap <= 1 or mobile * overlap > web:
        raise ValueError("Impossible intersection")
    result = web + mobile * (1 - overlap)
    if universe is not None:
        if universe < max(web, mobile) or result > universe:
            raise ValueError("Union exceeds common universe cap")
    validate_union((web, mobile), result)
    return result


def rows(universe=None):
    if universe is not None and (not Decimal(universe).is_finite() or universe < 0):
        raise ValueError("Population must be finite and nonnegative")
    yield ["case", "umber_M", "narrow_M", "broad_M", "broad_50pct_overlap_M"]
    with Path(__file__).with_name("assumptions.csv").open() as stream:
        for label, *values in list(csv.reader(stream))[1:]:
            d, u, s, g, a, i, k, w, m, p = map(Decimal, values)
            if not all(x.is_finite() for x in (d, u, s, g, a, i, k, w, m, p)):
                raise ValueError(label)
            if min(d, g, a, i, w, m) < 0 or not all(0 <= x <= 1 for x in (u, s, k)):
                raise ValueError(label)
            if universe is not None and d > universe:
                raise ValueError(f"{label}: desktop base exceeds shared population")
            groups = [d*u, d*s, g, a, i]
            narrow = sum(groups)*k
            try:
                validate_union(groups, narrow, universe)
                broad = union(w, m, p, universe)
                half = w + m / 2
                validate_union((w, m), half, universe)
            except ValueError as exc:
                raise ValueError(f"{label}: {exc}") from exc
            yield [label, d*u, narrow, broad, half]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population-m", help="Shared account population in millions")
    args = parser.parse_args()
    try:
        cap = Decimal(args.population_m) if args.population_m is not None else None
        output = list(rows(cap))
    except (ArithmeticError, ValueError) as exc:
        parser.error(str(exc))
    csv.writer(sys.stdout, lineterminator="\n").writerows(output)
