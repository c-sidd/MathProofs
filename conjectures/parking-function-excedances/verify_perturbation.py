"""Exact Sturm checks for rational perturbations of the parking determinant."""
from fractions import Fraction
from math import comb

from verify_root_counts import nonreal_count


def multiply(poly, constant, linear):
    out = [0] * (len(poly) + 1)
    for i, value in enumerate(poly):
        out[i] += constant * value
        out[i + 1] += linear * value
    return out


def polynomial(m, theta):
    """Clear denominators in m^m P, tracking the product and its intercept derivative."""
    product, derivative = [1], [0]
    for i in range(1, m + 1):
        derivative = multiply(derivative, 2 * m - 1, -i)
        for j, value in enumerate(product):
            derivative[j] += value
        product = multiply(product, 2 * m - 1, -i)
    row = [(x - y) * theta.denominator for x, y in zip(product, derivative)]
    row[1] += theta.numerator * m ** (m - 2)
    return row


if __name__ == "__main__":
    # Convert back to the independently tabulated six-car coefficient row.
    row = polynomial(6, Fraction(1))
    assert [sum(row[k] * comb(k, j) * (-1)**j for k in range(j, 7))
            for j in range(6, -1, -1)] == [
                720, 13320, 83376, 230376, 295091, 157736, 24636]
    expected = {
        12: [0, 0, 0, 2, 2],
        24: [0, 0, 0, 0, 4],
        36: [0, 0, 0, 2, 6],
        48: [0, 0, 2, 2, 6],
        60: [0, 0, 0, 4, 8],
    }
    for m, target in expected.items():
        # Rational approximation to 2 W(1/e), used only to choose test inputs.
        scale = m * m * Fraction(55692909, 10**8) ** m
        counts = [nonreal_count(polynomial(m, scale * c / 100))
                  for c in (30, 33, 35, 40, 80)]
        print(m, counts, flush=True)
        assert counts == target
