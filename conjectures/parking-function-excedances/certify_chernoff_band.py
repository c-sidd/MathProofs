"""Validate an off-axis zero and a half-plane bound. Requires python-flint."""
from flint import acb, arb, ctx

ctx.prec = 192
N = 1000
CENTER = acb("-0.398267646556237558840905975465",
             "5519551.311054285432397700108716106668")
RADIUS = arb("1e-20")
OUTER = arb("0.405518")
DECAY = arb("0.39")


def tail(first):
    # Sum j>N, using a_j >= (pi*(j-1))^(2/3) and the integral test.
    pi = arb.pi()
    y = (pi*(N-1))**(arb(2)/3)
    assert y > 1 and y > first
    return (3/(2*pi)*(-DECAY*(y-first)).exp()
            * (y/DECAY + 1/DECAY**2))


def certify():
    first = arb.airy_ai_zero(1)
    scale = first.airy()[1]
    gaps, ratios = [], []
    for j in range(2, N+1):
        root = arb.airy_ai_zero(j)
        gaps.append(first-root)
        ratios.append(scale/root.airy()[1])
    rem = tail(-first)
    assert rem < arb("1e-30")
    assert OUTER > DECAY and -CENTER.real-RADIUS > DECAY
    assert sum(abs(c)*(-OUTER*d).exp() for c, d in zip(ratios, gaps))+rem < 1
    terms = [c*(d*CENTER).exp() for c, d in zip(ratios, gaps)]
    value = 1+sum(terms)
    derivative = sum(t*d for t, d in zip(terms, gaps))
    second = sum(abs(c)*d*d*(-DECAY*d).exp() for c, d in zip(ratios, gaps))
    margin = RADIUS*abs(derivative)-abs(value)-second*RADIUS**2/2-rem
    assert margin > arb("1e-20")
    factor = arb(2)**(arb(5)/3)
    assert (-CENTER.real-RADIUS)*factor > arb("1.26442")
    assert OUTER*factor < arb("1.28744")
    print("Tail modulus bound:", rem)
    print("Linear comparison margin:", margin)
    print("Certified one simple zero and the half-plane exclusion.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    certify()
