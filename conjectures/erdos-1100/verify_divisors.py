"""Check the squarefree witnesses for the exact values and lower bounds."""

import argparse
from itertools import pairwise
from math import gcd, isqrt, prod


WITNESSES = (
    ((2,), 1),
    ((2, 3), 2),
    ((2, 3, 5), 4),
    ((2, 3, 5, 7), 7),
    ((2, 5, 7, 11, 19), 13),
    ((3, 5, 13, 19, 29, 41), 22),
    ((5, 11, 19, 127, 409, 863, 1259), 38),
    ((7, 53, 97, 271, 811, 1291, 2579, 53639), 61),
    ((7, 47, 127, 541, 1103, 1571, 1949, 2179, 5230403), 97),
    ((97, 967, 9631, 299017, 2200661, 3646231, 5225401, 14278247, 18314719,
      24367229, 40831657, 91422283), 405),
    ((233, 3583, 55147, 3298117, 35476163, 64754497, 99537439, 328434787, 442297489,
      620648549, 1146657251, 1668510637, 2994370909), 597),
)


# Distinct integer subset sums let Bertrand's postulate transfer these orders
# to squarefree prime products, as explained in the proof.
WEIGHT_WITNESSES = (
    ((6757, 10146, 13535, 18607, 21552, 22298, 22831, 24311, 24680, 25100,
      25861, 26326, 27051), 597),
    ((16576, 24890, 33204, 45645, 52871, 54702, 56009, 59637, 60545, 63441,
      64578, 66361, 78156, 116157), 895),
    ((36382, 54631, 72860, 100184, 116052, 120064, 122932, 130896, 132888,
      139244, 141742, 145654, 171542, 287504, 291332), 1311),
    ((32768, 65536, 81920, 106496, 118784, 124928, 128000, 129536, 130304,
      130688, 130880, 131072, 262067, 262144, 393170, 524300), 2578),
)


def verify(structured_through=16):
    if not __debug__:
        raise RuntimeError("run the certificate with assertions enabled")
    for primes, expected in WITNESSES:
        assert tuple(sorted(set(primes))) == primes
        assert all(p >= 2 and all(p % d for d in range(2, isqrt(p) + 1)) for p in primes)
        divisors = [1]
        for prime in primes:
            divisors += [prime * divisor for divisor in divisors]
        divisors.sort()
        assert len(set(divisors)) == 1 << len(primes)
        actual = sum(gcd(a, b) == 1 for a, b in pairwise(divisors))
        assert actual == expected
        print(f"{len(primes)} primes, N = {prod(primes):,}, {actual} coprime adjacencies")

    structured = []
    templates = (
        ((1, 2, 4), (4, 10, 18, 31, 56, 96, 154, 244, 382, 598, 938, 1470, 2304,
                     3633, 5726)),
        ((1, 4, 6, 8), (6, 14, 24, 43, 76, 126, 201, 339, 551, 909, 1469, 2366,
                        3825, 6230)),
    )
    for multiples, counts in templates:
        for m, expected in enumerate(counts, 1):
            if len(multiples) + m > structured_through:
                continue
            radix = 1 << m
            weights = [multiple * radix for multiple in multiples]
            weights.extend(2 * radix - 3 * (1 << i) for i in range(m))
            structured.append((tuple(sorted(weights)), expected))

    for weights, expected in (*WEIGHT_WITNESSES, *structured):
        assert tuple(sorted(set(weights))) == weights and weights[0] > 0
        levels = [(0, 0)]
        for i, weight in enumerate(weights):
            levels += [(total + weight, mask | (1 << i)) for total, mask in levels]
        levels.sort()
        assert len({total for total, _ in levels}) == 1 << len(weights)
        actual = sum((a & b) == 0 for (_, a), (_, b) in pairwise(levels))
        assert actual == expected
        print(f"{len(weights)} weights, {actual} disjoint adjacencies")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--structured-through', type=int, choices=(16, 17, 18), default=16,
                        help='maximum structured weight count (default: 16; larger full sorts are optional)')
    verify(parser.parse_args().structured_through)

