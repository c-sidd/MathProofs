"""Ball arithmetic certificate for the nearest reciprocal-Airy transform zeros.

Requires python-flint. See CHERNOFF-NEAREST.md for the analytic bounds.
"""
from flint import acb, acb_poly, arb, ctx

ctx.prec = 256
N = 720
STEP = 32
END = 196
PI = arb.pi()
ERROR = arb("1e-32")
CENTER = acb("-0.292613323828502864551013388327",
             "2.987246810866741558083743394141")
SMALL = arb("1e-22")
R = arb("3.1")


def bounds():
    assert arb(1).airy_ai() > arb("0.1") and arb(-1).airy_ai() > arb("0.1")
    assert 4*arb("4.1")**3/(27*arb("0.37")**2) < 75
    assert 2*arb(100).exp()/((2*PI*STEP).exp()-1) < ERROR/3
    assert 2*arb(-END).exp() < ERROR/3
    assert arb(100).exp()*(R/4)**(N+1)/(1-R/4) < ERROR/3


def polynomial():
    # Conjugate samples make the coefficients real.
    a = [arb(0)]*(N+1)
    a[0] = 1/arb(0).airy_ai()
    for j in range(1, END*STEP+1):
        w = acb(0, arb(j)/STEP)
        term = 2/w.airy_ai()
        for k in range(N+1):
            a[k] += term.real
            term *= -w/(k+1)
    coeffs = [v/(2*PI*STEP) for v in a]
    assert sum(abs(v)*arb("3.3")**k for k, v in enumerate(coeffs)) < 10**7
    return acb_poly(coeffs)


def isolate(p):
    assert abs(CENTER)+SMALL < R
    assert abs(CENTER.imag) > SMALL
    # Cauchy on radius 0.2 around the center bounds the quadratic remainder.
    s = SMALL/arb("0.2")
    assert abs(p(CENTER))+ERROR+10**7*s**2/(1-s) < SMALL*abs(p.derivative()(CENTER))
    factor = arb(2)**(arb(5)/3)
    assert factor*(abs(CENTER)-SMALL) > arb("9.52930803828041082022")
    assert factor*(abs(CENTER)+SMALL) < arb("9.52930803828041082024")
    print("Two disjoint simple-root disks certified.", flush=True)


def count(p):
    arcs = 4096
    d = 2*PI*R/arcs
    ratio = d/arb("0.2")
    tail = 10**7*ratio**9/(1-ratio)
    derivs = [p]
    for k in range(1, 9):
        derivs.append(derivs[-1].derivative()*acb(arb(1)/k))
    step = (acb(0, 2*PI/arcs)).exp()
    point = acb(R)
    value = p(point)
    angle = arb(0)
    for _ in range(arcs):
        variation = sum(abs(derivs[k](point))*d**k for k in range(1, 9))+tail
        assert variation+ERROR < abs(value)
        point *= step
        nxt = p(point)
        angle += (nxt/value).arg()
        value = nxt
    turns = angle/(2*PI)
    assert turns > arb("1.99") and turns < arb("2.01")
    print("Exactly two zeros in |x| < 3.1.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    bounds()
    p = polynomial()
    isolate(p)
    count(p)
