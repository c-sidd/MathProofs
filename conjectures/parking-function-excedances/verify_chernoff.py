"""Numerical cross-checks of three representations. Requires mpmath."""
import mpmath as mp


def fourier(x):
    def term(y):
        return mp.exp(-1j*y*x)/mp.airyai(1j*y)
    return sum(mp.quad(term, [a, b], method="gauss-legendre", maxdegree=6)
               for a, b in zip(range(-48, 48, 8), range(-40, 49, 8)))/(2*mp.pi)


def parabola(x):
    def term(u):
        v = mp.re(x)+1j*u
        return v*mp.exp(-x*v*v)/mp.airyai(v*v)
    return sum(mp.quad(term, [a, a+1], method="gauss-legendre", maxdegree=6)
               for a in range(-9, 9))/mp.pi


def residues(x):
    def term(k):
        root = mp.airyaizero(k)
        return mp.exp(-x*root)/mp.airyai(root, 1)
    return mp.fsum(term(k) for k in range(1, 81))


if __name__ == "__main__":
    mp.mp.dps = 28
    for x, alternate in [(mp.mpc(-2, 1), residues), (mp.mpc(2, 1), parabola)]:
        ref = fourier(x)
        error = abs(alternate(x)/ref-1)
        print(x, mp.nstr(ref, 14), "relative discrepancy", mp.nstr(error, 5), flush=True)
        assert error < mp.mpf("1e-12")
