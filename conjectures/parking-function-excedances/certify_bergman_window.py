"""Continuous finite-height hole-probability check for the Airy transform.

Requires python-flint and numpy. Numerical guesses never determine a count.
"""
from flint import acb, acb_poly, arb, ctx
import numpy as np

ctx.prec = 128
T, N, PARTS, GRID = 12, 5, 40, 1024
J, DEG = 8000, 220
R = arb('1.45')
B = arb(5)/3
PI = arb.pi()


def residues():
    first = arb.airy_ai_zero(1)
    derivative = first.airy()[1]
    rows = []
    for j in range(2, J+1):
        root = arb.airy_ai_zero(j)
        rows.append((first-root, derivative/root.airy()[1]))
    decay = (B-R)*N**2/(T+1)**2
    y = (PI*(J-1))**(arb(2)/3)
    assert y > 1
    tail = 3/(2*PI)*(-decay*(y+first)).exp()*(y/decay+1/decay**2)
    return rows, tail+J*(R/B)**(DEG+1)/(1-R/B)


def local_polynomial(mid, rows):
    scale = (N/mid)**2
    center = acb(-B*scale, mid)
    a = [acb(0)]*(DEG+1)
    a[0] = acb(1)
    for gap, weight in rows:
        term = weight*(center*gap).exp()
        step = scale*gap
        for k in range(DEG+1):
            a[k] += term
            term *= step/(k+1)
    return acb_poly(a)


def winding(p, err):
    deriv = p.derivative()
    second = sum(abs(c)*k*(k-1)*R**(k-2)
                 for k, c in enumerate(p.coeffs()) if k >= 2)

    def arc(x, y, depth):
        assert depth < 32
        z = R*acb(0, 2*PI*x).exp()
        f = p(z)
        length = 2*PI*R*(y-x)
        if abs(f) > err + length*abs(deriv(z)) + second*length**2/2:
            return (p(R*acb(0, 2*PI*y).exp())/f).arg()
        h = (x+y)/2
        return arc(x, h, depth+1)+arc(h, y, depth+1)

    turns = arc(arb(0), arb(1), 0)/(2*PI)
    count = round(float(turns))
    assert abs(turns-count) < arb('0.01') and count >= 0
    return count, second


def isolate(p, count, second, err):
    if not count:
        return []
    # The power sums from a sampled contour are only starting points.
    a = np.array([complex(c) for c in p.coeffs()])
    w = float(R)*np.exp(2j*np.pi*np.arange(2048)/2048)
    val = np.polynomial.polynomial.polyval
    ratio = w*val(w, np.arange(1, len(a))*a[1:])/val(w, a)
    sums = [np.mean(w**j*ratio) for j in range(1, count+1)]
    coeffs = [1.]
    for j in range(1, count+1):
        coeffs.append(-sum(coeffs[j-i]*sums[i-1] for i in range(1, j+1))/j)
    roots = []
    dp = p.derivative()
    for guess in np.roots(coeffs):
        for _ in range(7):
            guess -= complex(p(complex(guess))/dp(complex(guess)))
        c = acb(complex(guess))
        rad = arb('0.00001')
        assert abs(c)+rad < R
        assert abs(dp(c))*rad > abs(p(c))+err+second*rad**2/2
        assert all(abs(c-u) > 2*rad for u in roots)
        roots.append(c)
    assert len(roots) == count
    return roots


def classify(mid, roots):
    scale = (N/mid)**2
    width = arb(1)/(2*PARTS)
    def displacement(delta):
        return delta/scale + 3*delta/(mid-delta)*3
    assert arb(4)/3 + displacement(width) < R
    if not roots:
        return GRID, 0
    empty = uncertain = 0
    for k in range(GRID):
        y = mid + (arb(2*k+1)/GRID-1)*width
        ratio = (mid/y)**2
        center = acb(B*(1-ratio), (y-mid)/scale)
        radius = 4*ratio/3
        tol = arb('0.00001')+displacement(width/GRID)
        if all(abs(c-center) > radius+tol for c in roots):
            empty += 1
        elif not any(abs(c-center) < radius-tol for c in roots):
            uncertain += 1
    return empty, uncertain


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    rows, err = residues()
    print("Uniform error", err, flush=True)
    empty = uncertain = 0
    for j in range(PARTS):
        mid = T+arb(2*j+1)/(2*PARTS)
        p = local_polynomial(mid, rows)
        count, second = winding(p, err)
        roots = isolate(p, count, second, err)
        e, u = classify(mid, roots)
        empty += e
        uncertain += u
        print(j, count, e, u, flush=True)
    print(empty, empty+uncertain, PARTS*GRID)
