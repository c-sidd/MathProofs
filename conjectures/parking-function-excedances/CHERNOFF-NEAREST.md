# The closest zeros of the parabolic parking limit

**Computer-assisted result (research draft).** In the notation of the [reciprocal Airy integral](CHERNOFF-ZEROS.md), $A(x)$ has exactly two zeros in $|x|\le3.1$. They are simple, one in each disk of radius $10^{-22}$ centered at
```math
-0.292613323828502864551013388327
\ \pm\ 2.987246810866741558083743394141\,i.
```
For the [parking limit](PARABOLIC-WINDOW.md) $P(z)=eD(z/2)/2$ the corresponding coordinates are $z=-2^{5/3}x$. Thus the closest pair is approximately $0.928989396130554\pm9.483917460117029i$, and the common modulus $d$ satisfies
```math
9.52930803828041082022<d<9.52930803828041082024.
```
For the entire continuation of the Chernoff density $p(t)=D(2t)D(-2t)/2$ the four closest zeros are simple, at both signs of the parking pair divided by four. They are distinct since neither coordinate vanishes.

In particular, assuming the [parabolic window theorem](PARABOLIC-WINDOW.md), for $\sqrt n=o(r)$ and $r=o(n^{4/5})$ the distance from the finite transition center satisfies
```math
\min_{E_{n-r,n}(t)=0}|\log t-s_n|=(d+o(1))(r/n^2)^{1/3}.
```
The numerical enclosure concerns $d$ only. There is no finite-size error bound here for the convergence of the parking roots, and the reference point in the log coordinate is $s_n$.

## Replay

Run [certify_chernoff.py](certify_chernoff.py) with Python and `python-flint==0.9.0` installed. The program uses 256-bit Arb complex balls. It checks the numerical inequalities below, including all contour subdivisions. The analytic estimates reducing the integral to finite arithmetic are given here.

## An explicit strip estimate

Write $w=a+iy$ and $|a|\le1$. The function $1/\operatorname{Ai}(w)$ has no poles in this strip by the [Airy zero locations](https://dlmf.nist.gov/9.9). For bounded $y$ one can use $|\operatorname{Ai}(a+iy)|\ge\operatorname{Ai}(a)>1/10$. Indeed the genus-one Hadamard product has only real zeros, so each factor increases in modulus away from the real axis at fixed real part and the real exponential prefactor has unchanged modulus. The order $3/2$ follows from the [Airy asymptotics](https://dlmf.nist.gov/9.7). The minimum on $[-1,1]$ occurs at an endpoint by concavity on $[-1,0]$ and decrease on $[0,1]$, and both endpoint inequalities are checked by Arb.

For $Y=|y|\ge12$ we use
```math
|1/\operatorname{Ai}(w)|\le 8 Y^{1/4}e^{-0.37Y^{3/2}}.
```
To verify this, put $\zeta=2w^{3/2}/3$ with principal powers. The [Airy–Bessel formula](https://dlmf.nist.gov/9.6.E2) and [integral for $K_{1/3}$](https://dlmf.nist.gov/10.32.E8) give
```math
\operatorname{Ai}(w)=\frac{e^{-\zeta}}{2\sqrt\pi\, w^{1/4}}
\frac1{\Gamma(5/6)}\int_0^\infty e^{-s}s^{-1/6}
  (1+s/(2\zeta))^{-1/6}\,ds.
```
Substitute $s=\zeta(t-1)$ in the Bessel integral over $t\ge1$ first for positive $w$, then continue analytically to $|\arg w|<2\pi/3$. Here $|\arg\zeta|\le3(\pi/2+1/12)/2<5\pi/6$, so $|1+v/\zeta|\ge1/2$ for $v\ge0$. By the derivative bound along the segment, the normalized integral differs from one by at most $2^{7/6}(5/6)/(12|\zeta|)<1/2$. Also
$\operatorname{Re}\zeta\le-\sqrt2 Y^{3/2}/3+\sqrt{Y+1}\le-0.37Y^{3/2}$
by integrating the derivative horizontally. Together with $|w|\le Y+1$ this proves the stated estimate.

## Finite approximation with a uniform error

For $|x|\le4$ put $f_x(y)=e^{-ixy}/(2\pi\operatorname{Ai}(iy))$, so $A(x)=\int_\mathbb R f_x(y)\,dy$. On $|\operatorname{Im}y|\le1$ let $Y=|\operatorname{Re}y|$. The previous bounds imply
```math
|f_x(y)|\le e^{90-0.05Y},\qquad
|f_x(y)|\le e^{-Y}\quad(Y\ge196).
```
Indeed for $Y\le12$ use $10e^{4(Y+1)}$. Beyond 12 use $8Y^{1/4}e^{4+4Y-0.37Y^{3/2}}$, the bound $Y^{1/4}\le 10e^{0.05Y}$ and $\max_{Y\ge0}(4.1Y-0.37Y^{3/2})<75$. Beyond 196 use $0.37\sqrt Y\ge5.18$. The strip-line integrals and the absolute trapezoidal sums at spacing $1/32$ are therefore less than $e^{100}$, by integration or geometric summation.

Poisson summation at this spacing gives an error at most $2e^{100}/(e^{64\pi}-1)$ for the infinite trapezoidal rule. In detail, periodize $f_x$ with period $1/32$ and multiply by the period. The Fourier coefficient at integer $j$ is the integral against $e^{-64\pi i j y}$. Shift vertically to the boundary giving decay $e^{-64\pi |j|}$ for $j\ne0$. Absolute convergence then permits evaluation at zero. Discarding the samples with $|y|>196$ costs at most $2e^{-196}$.

Let $T$ be the remaining finite trapezoidal sum. It is analytic and bounded by $e^{100}$ on $|x|\le4$. For its degree-720 Taylor polynomial $Q$ at zero, the additional error on $|x|\le3.1$ is at most $e^{100}(3.1/4)^{721}/(1-3.1/4)$ by Cauchy's estimate. The program verifies that the three bounds total less than $10^{-32}$. It calculates the coefficients of $Q$ by pairing conjugate samples at opposite $y$ and expanding $e^{-ixy}$.

## Root isolation and exclusion

The script verifies $\sum_k |Q_k|3.3^k<10^7$. Thus at any center $c$ with $|c|\le3.1$ the Taylor tail from degree $j$ at distance $d'<0.2$ is bounded by
$10^7(d'/0.2)^j/(1-d'/0.2)$.
At the stated upper center the constant term, the tail from degree two and the integral approximation error together have modulus bound smaller than $10^{-22}|Q'(c)|$. Rouché's theorem against the linear term gives exactly one zero there. Conjugation gives the other disk.

For exclusion, subdivide $|x|=3.1$ into 4096 equal arcs. For each starting point $c$ the program bounds the variation of $Q$ along the arc by summing absolute Taylor terms of degrees one through eight using the arc length as distance, then adding the tail from degree nine. The variation plus $10^{-32}$ is strictly less than $|Q(c)|$ each time. Hence $A$ and $Q$ have equal winding by Rouché, and the image arc under $Q$ lies in a disk about its starting value excluding zero. Its argument increment is therefore the principal argument of the endpoint ratio. The sum divided by $2\pi$ lies strictly between $1.99$ and $2.01$. The argument principle gives exactly two zeros in the full disk, accounting for both isolated roots.
