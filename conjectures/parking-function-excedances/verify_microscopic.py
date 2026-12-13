"""Numerical consistency check of the residue and odd-frequency formulas."""
from cmath import exp
from math import fsum, pi, sqrt


def total(values):
    data = list(values)
    return complex(fsum(v.real for v in data), fsum(v.imag for v in data))


def model(t, w, length):
    return total((-1j)**k * exp((w+1j*t**3/3)/(2*k+1)**2)/(2*k+1)**1.5
                 for k in range(length))


def test():
    from flint import arb, ctx
    ctx.prec = 96
    # Use Airy balls to generate data and ordinary complex floats for the sums.
    roots = []
    leading = []
    for j in range(1, 240001):
        root = arb.airy_ai_zero(j)
        roots.append((-float(root), 1/float(root.airy()[1])))
        b = (1.5*pi*(j-0.25))**(2/3)
        leading.append((b, (-1)**(j-1)*sqrt(pi)*b**(-0.25)))
    print("height   Airy/model error   leading-residue/model error")
    for t in (16, 24, 32, 40, 48, 56):
        w = -8.0
        x = 1j*t+w/t**2
        airy_sum = total(c*exp(a*x) for a, c in roots)/(2j*t)
        estimate = model(t, w, 100000)
        leading_sum = total(c*exp(a*x) for a, c in leading)/(2j*t)
        print(t, abs(airy_sum-estimate), abs(leading_sum-estimate), flush=True)


if __name__ == "__main__":
    test()
