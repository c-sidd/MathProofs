"""Check the first periodic index by powering the weighted height matrix."""


def multiply(a, b, modulus):
    size = len(a)
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) % modulus
             for col in columns] for row in a]


def count(n, precision):
    """Return L_n modulo 3^precision from T^(2n), without a path recurrence."""
    modulus = 3**precision
    # At height H, the next up-step weighs (2H+1)^2 = 3^(2 ceil(r/2)).
    # Every path above H includes that zero factor, so states 0..H suffice.
    height = (3**((precision + 1) // 2) - 1) // 2
    size = height + 1
    transition = [[0] * size for _ in range(size)]
    for h in range(size):
        if h < height:
            transition[h][h + 1] = (2 * h + 1)**2 % modulus
        if h:
            transition[h][h - 1] = 1
    state = [[int(i == j) for j in range(size)] for i in range(size)]
    exponent = 2 * n
    while exponent:
        if exponent & 1:
            state = multiply(state, transition, modulus)
        exponent //= 2
        if exponent:
            transition = multiply(transition, transition, modulus)
    return state[0][0]


def main():
    print('r | modulus | period | start | L_start | L_(start+period) | L_(start-1) | L_(start-1+period)')
    for r in range(3, 9):
        period = 2 * 3**(r - 3)
        start = max(1, (r - 3) // 2)
        a, b = count(start, r), count(start + period, r)
        c, d = count(start - 1, r), count(start - 1 + period, r)
        if a != b or c == d:
            raise ArithmeticError(f'period boundary mismatch at precision {r}: {(a, b, c, d)}')
        print(r, 3**r, period, start, a, b, c, d, sep=' | ')
    witness = count(1, 7), count(163, 7)
    if witness != (1, 730):
        raise ArithmeticError(f'pure-periodicity witness mismatch: {witness}')
    print(f'L_1={witness[0]}, L_163={witness[1]} modulo 2187')


if __name__ == '__main__':
    main()
