"""Exact finite checks for prefix replacement in the parabolic window."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def mass(rows, cutoff):
    # Category 0 lies outside the tested suffix. Others are ordered from the end.
    total = Q(0)
    for word in product(range(cutoff+1), repeat=len(rows)):
        if all(sum(0 < j <= k for j in word) <= k for k in range(1, cutoff+1)):
            total += prod(row[j] for row, j in zip(rows, word))
    return total


def block_mass(rows, cutoff, k):
    # Replace the first k categories by a single category, then apply b_k.
    grouped = [[row[0], sum(row[1:k+1]), *row[k+1:]] for row in rows]
    total = Q(0)
    for word in product(range(cutoff-k+2), repeat=len(rows)):
        j = word.count(1)
        if j > k or any(sum(0 < x <= 1+l for x in word) > k+l
                        for l in range(1, cutoff-k+1)):
            continue
        prob = Q(k+1-j, k+1)*Q(k+1, k)**j
        total += prob*prod(row[x] for row, x in zip(grouped, word))
    return total


def check(n, m, cutoff, k):
    rows = []
    for i in range(1, m+1):
        tail = [Q(3 if j > i else 2, 3*n-i) for j in range(n, n-cutoff, -1)]
        rows.append([1-sum(tail), *tail])
    original = mass(rows, cutoff)
    for pick in (min, max):
        modified = []
        for row in rows:
            a = pick(row[1:k+1])
            new = [row[0]+sum(row[1:k+1])-k*a, *([a]*k), *row[k+1:]]
            assert min(new) >= 0 and sum(new) == 1
            modified.append(new)
        value = mass(modified, cutoff)
        assert value == block_mass(modified, cutoff, k)
        assert value >= original if pick is min else value <= original


if __name__ == "__main__":
    count = 0
    for n in range(3, 8):
        for m in range(2, min(5, n-1)+1):
            for cutoff in range(1, n):
                # The outside category must fund even the all-maximum replacement.
                if 3*cutoff > 3*n-m:
                    continue
                for k in range(1, cutoff+1):
                    check(n, m, cutoff, k)
                    count += 1
    print(f"Both replacements and terminal averaging passed for {count} cases.")
