"""Finite checks of the rotating-cut and tilted-law arguments."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def check(n, m):
    N = n+1
    D = N-m
    t = Q(5, 4)
    # A decreasing column tilt, constant initially.
    g = [Q(9, 10)**max(j-N//2, 0) for j in range(1, N+1)]
    p, q = [], []
    for i in range(1, m+1):
        row = [t if j > i else Q(1) for j in range(1, N+1)]
        p.append([v/sum(row) for v in row])
        adjusted = [x*y for x, y in zip(row, g)]
        q.append([v/sum(adjusted) for v in adjusted])
    prefactor = prod(sum(x*y for x, y in zip(row, g)) for row in p)/prod(g)
    sums = [Q(0)]*N
    success_q = Q(0)
    for word in product(range(1, N+1), repeat=m):
        path = [sum(j <= k for j in word)-k for k in range(N+1)]
        minimum = min(path)
        good = {path.index(v) for v in range(minimum, minimum+D)}
        for width in range(1, N+1):
            # Number of lowest valid levels that no earlier prefix reached.
            lower = min(D, min(path[:N-width+1])-minimum)
            assert sum(k > N-width for k in good) >= lower
        mass_q = prod(row[j-1] for row, j in zip(q, word))
        for k in range(1, N+1):
            shifted = [(j-k-1) % N+1 for j in word]
            for i, (j, new) in enumerate(zip(word, shifted), 1):
                change = ((i-j) % N < N-k) - (N-j < N-k)
                assert (new > i) - (j > i) == change
            parks = all(j <= D+i for i, j in enumerate(sorted(shifted)))
            assert parks == (k in good)
            if parks:
                mass_p = prod(row[j-1] for row, j in zip(p, shifted))
                sums[k-1] += mass_q*(mass_p/mass_q)
                if k == N:
                    assert mass_p <= mass_q*prefactor
                    success_q += mass_q
    assert len(set(sums)) == 1
    uniform_part = N*min(min(row) for row in q)
    assert success_q <= 1-m*uniform_part/N


if __name__ == "__main__":
    for n in range(1, 5):
        for m in range(1, n+1):
            check(n, m)
    print("All 10 sizes passed the exact cut, likelihood and thinning checks.")
