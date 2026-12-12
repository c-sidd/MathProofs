"""Check the circle identities by enumeration and report finite tail rates."""
from itertools import product
from math import comb, log

from verify_root_counts import worpitzky_rows


def check_circle(n, m):
    N = n + 1
    D = N - m
    for word in product(range(1, N+1), repeat=m):
        delta = m*(m+1)//2 - sum(word)
        exc = sum(j > i for i, j in enumerate(word, 1))
        assert sum((i-j) % N for i, j in enumerate(word, 1)) == N*exc + delta
        values, valid = [], []
        for k in range(1, N+1):
            shifted = sorted((j-k-1) % N + 1 for j in word)
            value = m*(m+1)//2 - sum(shifted)
            assert value == delta + m*k - N*sum(j <= k for j in word)
            values.append(value)
            if all(j <= n-m+i for i, j in enumerate(shifted, 1)):
                valid.append(value)
        assert len(valid) == D
        assert max(values) - min(valid) <= 2*D*N
        assert 2*sum(values) == -m*D*N


def tails(limit=192):
    choose = [[comb(n, k) for k in range(n+1)] for n in range(limit+2)]
    for n, row in enumerate(worpitzky_rows(limit, choose), 1):
        if n not in (24, 48, 96, 144, 192):
            continue
        total = sum(row)
        assert total == (n+1)**(n-1)
        # For even n, ceil(0.3*n^(3/4)) by integer comparison.
        step = next(k for k in range(n+1) if (10*k)**4 >= 81*n**3)
        low = sum(row[:n//2-step+1])
        high = sum(row[n//2+step:])
        rates = [(log(total)-log(count))/(0.09*n**0.5) for count in (low, high)]
        print(n, *rates)


if __name__ == "__main__":
    for n in range(1, 6):
        for m in range(1, n+1):
            check_circle(n, m)
    print("Circular identities passed. Columns are n, lower rate, upper rate.")
    tails()
