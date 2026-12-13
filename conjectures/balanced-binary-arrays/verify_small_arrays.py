"""Cross-check the balanced-array counter by enumerating small labelled arrays."""

from collections import Counter
from itertools import product

from search_arrays import independent_coefficient


def direct_counts(rows, columns, cap):
    """Return the counts indexed by common column sum."""
    counts = Counter()
    for bits in product((0, 1), repeat=rows * columns):
        if any(sum(bits[start:start + columns]) > cap
               for start in range(0, len(bits), columns)):
            continue
        column_sums = [sum(bits[col::columns]) for col in range(columns)]
        if len(set(column_sums)) == 1:
            counts[column_sums[0]] += 1
    return [counts[k] for k in range(rows + 1)]


def main():
    checked = 0
    for rows in range(1, 5):
        for columns in range(1, 5):
            for cap in range(columns + 1):
                actual = direct_counts(rows, columns, cap)
                expected = [
                    independent_coefficient(rows, cap, columns, k)
                    for k in range(rows + 1)
                ]
                if actual != expected:
                    raise AssertionError(
                        f"{rows=} {columns=} {cap=}: enumerated {actual}, counter returned {expected}"
                    )
                checked += 1

    if direct_counts(2, 2, 0) != [1, 0, 0]:
        raise AssertionError("a cap of zero should allow only the all-zero array")
    if direct_counts(2, 2, 1) != [1, 2, 0]:
        raise AssertionError("a cap of one should exclude the all-one array")
    print(f"Verified {checked} labelled-array cases against the exact counter.")


if __name__ == "__main__":
    main()
