"""Exact finite checks for the terminal grouping and the phase variance."""
from fractions import Fraction as Q
from itertools import product


# Gaussian integers as pairs, with terminal weight t = 1+i.
def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def passes(word, n, L):
    return all(sum(j > n-k for j in word) <= k for k in range(1, L+1))


def grouped(m, n, L):
    # Outside is represented by zero.
    spots = list(range(n-L+1, n+1))
    regular = min(m, n-L)
    coeff = [(1, 0)]
    for i in range(1, regular+1):
        nxt = [(0, 0)]*(len(coeff)+1)
        for j, c in enumerate(coeff):
            nxt[j] = add(nxt[j], mul(c, (n-L, n-L-i)))
            nxt[j+1] = add(nxt[j+1], mul(c, (L, L)))
        coeff = nxt
    total = (0, 0)
    for word in product([0]+spots, repeat=m-regular):
        weight = (1, 0)
        for i, spot in enumerate(word, regular+1):
            value = (1, int(spot > i)) if spot else (n-L, 0)
            weight = mul(weight, value)
        for j, pair in enumerate(coeff[:L+1]):
            passing = sum(passes(word+hits, n, L) for hits in product(spots, repeat=j))
            # Average the suffix event over uniform hits.
            assert all(v % L**j == 0 for v in pair)
            term = tuple(v//L**j*passing for v in pair)
            total = add(total, mul(weight, term))
    return total


def check_grouping(n, m):
    totals = [(0, 0)]*n
    for word in product(range(1, n+1), repeat=m):
        w = (1, 0)
        for i, spot in enumerate(word, 1):
            if spot > i:
                w = mul(w, (1, 1))
        for L in range(1, n+1):
            if not passes(word, n, L):
                break
            totals[L-1] = add(totals[L-1], w)
    for L, total in enumerate(totals, 1):
        assert grouped(m, n, L) == total


def check_variance(n, L):
    u = Q(L, n)
    def variance(i, size):
        return Q(i*(size-i), size**2) if i < size else Q(0)
    loss = sum(variance(i, n)-(1-u)*variance(i, n-L) for i in range(1, n+1))
    if L == n:
        assert loss <= Q(L, 6)
        return
    assert loss == L*(2-u)/6
    phases = [Q(i, n-L) for i in range(1, n-L+1)]
    avg = sum(phases)/len(phases)
    cancellation = u*(1-u)*sum((x-avg)**2 for x in phases)
    assert (loss-cancellation)/(2*L) == (3-u*u+Q(1, n*n))/24


if __name__ == "__main__":
    for n in range(2, 7):
        for m in range(1, n):
            check_grouping(n, m)
    for n in range(2, 51):
        for L in range(1, n+1):
            check_variance(n, L)
    print("70 grouped suffix masses and 1274 variance checks passed.")
