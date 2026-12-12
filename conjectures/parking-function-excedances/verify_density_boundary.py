"""Direct suffix enumeration for the two correction bounds, with integer weights."""
from math import comb

from verify_root_counts import nonreal_count


def success(m, n, y):
    # At each spot choose a subset of the remaining cars. Discard overloaded suffixes.
    full = (1 << m) - 1
    states = {0: 1}
    for spot in range(n, 0, -1):
        nxt = {}
        for used, count in states.items():
            free = full ^ used
            new = free
            while True:
                total = used | new
                if total.bit_count() <= n - spot + 1:
                    weight = (1 - y) ** ((new >> (spot - 1)).bit_count())
                    nxt[total] = nxt.get(total, 0) + count * weight
                if not new:
                    break
                new = (new - 1) & free
        states = nxt
    return states[full]


def determinant(m, n, y):
    product, derivative = 1, 0
    for i in range(1, m + 1):
        factor = n + 1 - i * y
        product, derivative = product * factor, derivative * factor + product
    return product - derivative


def coefficients(values):
    # Newton interpolation at consecutive integers in the falling factorial basis.
    basis = [1]
    out = []
    factorial = 1
    while values:
        k = len(out)
        out.append(0)
        scale, remainder = divmod(values[0], factorial)
        assert not remainder
        for i, value in enumerate(basis):
            out[i] += scale * value
        basis = [a - k * b for a, b in zip([0] + basis, basis + [0])]
        factorial *= k + 1
        values = [b - a for a, b in zip(values, values[1:])]
    return out


if __name__ == "__main__":
    for m in range(3, 10):
        counts = []
        for n in range(m + 1, 2 * m):
            row = coefficients([success(m, n, y) for y in range(m + 1)])
            det = coefficients([determinant(m, n, y) for y in range(m + 1)])
            correction = [a - b for a, b in zip(row, det)]
            M = n - m + 1
            d = m - M
            assert row[0] == M * (n + 1)**(m - 1)
            assert correction[0] == 0 and not any(correction[d + 1:])
            if d:
                outside = 1 if d == 1 else M * (m - 1)**(d - 2)
                assert correction[1] >= comb(m - 1, M) * (M + 1)**(M - 1) * outside
            counts.append(nonreal_count(row))
        print(m, counts, flush=True)
