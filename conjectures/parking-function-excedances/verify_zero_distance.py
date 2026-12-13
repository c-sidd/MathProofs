"""Ball checks for the first periodic approximations. Requires python-flint."""
from math import gcd, lcm
from flint import arb, acb, acb_poly, ctx


def check(limit):
    odds = range(1, limit+1, 2)
    period = lcm(*(m*m for m in odds))
    powers = [period//(m*m) - period//(limit*limit) for m in odds]
    stride = gcd(*powers)
    # Solve in Y=X^stride. All stride lifts have equal modulus.
    coefficients = [acb(0)]*(powers[0]//stride+1)
    for k, (m, power) in enumerate(zip(odds, powers)):
        coefficients[power//stride] = acb(0, -1)**k/(m*arb(m).sqrt())
    roots = acb_poly(coefficients).roots(tol=1e-28, maxprec=512)
    assert len(roots)*stride == powers[0]
    assert powers[0]*limit**2 == period*(limit**2-1)
    depths = [-period*abs(root).log()/stride for root in roots]
    assert all(a > arb("0.2") for a in depths)
    moment = sum(depths)*stride/period
    target = arb(limit).log()*3/2
    assert abs(moment-target) < arb("1e-20")
    print(f"M={limit}, lifted roots={powers[0]}, moment={moment}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    ctx.prec = 192
    check(3)
    check(5)
