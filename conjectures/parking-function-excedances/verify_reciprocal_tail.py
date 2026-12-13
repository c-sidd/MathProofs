"""Exact checks for the reciprocal-square relation and prime-block arguments."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt


def layers(values):
    rest = list(values)
    factors = defaultdict(lambda: 1)
    for p in range(2, max(values)+1):
        while True:
            indices = tuple(i for i, n in enumerate(rest) if n % p == 0)
            if not indices:
                break
            assert len(indices) >= 2
            factors[indices] *= p
            for i in indices:
                rest[i] //= p
    assert rest == [1]*len(values)
    return factors


def check_relations():
    pairs = defaultdict(list)
    for x in range(1, 200, 2):
        for y in range(1, x+1, 2):
            pairs[Q(1, x*x)+Q(1, y*y)].append((x, y))
    assert (7, 7) in pairs[Q(1, 35**2)+Q(1, 5**2)]
    count = 0
    for group in pairs.values():
        for left, right in combinations(group, 2):
            values = left+right
            assert set(left).isdisjoint(right)
            factors = layers(values)
            terms = [Q(sign, n*n) for sign, n in zip((1, 1, -1, -1), values)]
            for subset, d in factors.items():
                if len(subset) == 2:
                    u = sum(terms[i]*d**2 for i in subset)
                    v = sum(terms[i] for i in range(4) if i not in subset)
                    assert v and -u/v == d**2
            count += 1
    # Exact fourth moment for the sum with coefficient one on each odd index.
    moment = sum(sum(1 if x == y else 2 for x, y in group)**2
                 for group in pairs.values())
    assert moment > 2*100**2-100 and count > 0
    print(count, "non-pairing collisions. Fourth moment:", moment)


def check_blocks():
    count = 0
    for p in range(5, 150):
        if any(p % k == 0 for k in range(2, isqrt(p)+1)):
            continue
        frequencies = set()
        for k in range(1, p//2+1, 2):
            f = pow(k*k, -1, p*p)
            assert f and f not in frequencies and -f % (p*p) not in frequencies
            frequencies.add(f)
            # Vary the p residue by one while keeping the k residue fixed.
            change = k*k*f
            assert change % (p*p) == 1 and change % (k*k) == 0
            assert Q(change, (p*k)**2) == Q(f, p*p)
            count += 1
    print(count, "distinct-up-to-sign prime-block characters checked.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    check_relations()
    check_blocks()
