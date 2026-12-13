"""Check the terminal-block decomposition and the quadratic drift exactly."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def check(n, m):
    r = n-m
    # Integer weights proportional to t=3/2. Count first by direct parking.
    direct = 0
    for word in product(range(1, n+1), repeat=m):
        if all(spot <= r+i for i, spot in enumerate(sorted(word), 1)):
            direct += prod(3 if spot > i else 2 for i, spot in enumerate(word, 1))

    # Zero denotes an unspecified hit in the terminal block.
    grouped = 0
    for word in product(range(m+1), repeat=m):
        j = word.count(0)
        if j > r:
            continue
        barrier = max(sum(spot > m-k for spot in word)-k for k in range(m+1))
        if j+barrier > r:
            continue
        ways = (r-j+1)*(r+1)**(j-1) if j else 1
        grouped += ways*prod(3 if spot == 0 or spot > i else 2
                             for i, spot in enumerate(word, 1))
    assert direct == grouped

    rows = [3*n-i for i in range(1, m+1)]
    intensity = sum(Q(3, d) for d in rows)
    for k in range(m+1):
        mean = sum(Q(sum(3 if spot > i else 2 for spot in range(m-k+1, m+1)), d)
                   for i, d in enumerate(rows, 1))
        deficit = sum(Q(i-m+k, rows[i-1]) for i in range(m-k+1, m+1))
        assert mean == k*intensity-deficit
        assert Q(comb(k+1, 2), 3*n) <= deficit <= Q(comb(k+1, 2), 2*n)


if __name__ == "__main__":
    for n in range(2, 8):
        for m in range(1, n):
            check(n, m)
    print("All 21 sizes passed the terminal decomposition and drift checks.")
