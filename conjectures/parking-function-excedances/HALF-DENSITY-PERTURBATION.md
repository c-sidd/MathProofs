# How much weight makes the first two roots collide?

Take $m\ge4$ cars and $2m-2$ spaces. In the [one-spot correction](HALF-DENSITY-BOUNDARY.md#the-correction-at-one-terminal-spot), transfer only a fraction $0\le\theta\le1$ of the mass $1-t$ back to spot $m$ in the last row. In the coordinate $y=1-1/t$ the normalized polynomial becomes
```math
P_{m,\theta}(y)=T_m(y)+\theta y/m^2,\qquad
T_m(y)=\prod_i q_i-\frac1m\sum_i\prod_{j\ne i}q_j,
\quad q_i=2-1/m-iy/m,\quad 1\le i\le m.
```
This interpolates between the artificial determinant and the ordinary parking polynomial. Only $\theta=1$ gives the original weights.

Let $b$ be the positive solution of $be^b=e^{-1}$ and put
```math
z=2+2b,\quad \rho=2b\approx0.55692909,\qquad
C=\frac{2b^{1/2+1/z}}{z}\sqrt{\frac14+\frac{\pi^2}{z^2}}
\approx0.33209032.
```

**Theorem.** For all sufficiently large $m$, the first collision occurs at
$\theta_{\rm crit}(m)\sim C m^2\rho^m$.
Below this value all roots are real and simple. At the critical value all are real with at least one double root. Above it the number of nonreal roots is positive and never decreases as the transfer increases to one.

More precisely, if $\theta_m/(m^2\rho^m)\to c>0$ and $N_m$ counts nonreal roots with multiplicity, then
```math
\lim_{m\to\infty}\frac{N_m}{\sqrt m}
=\frac4{z^2}\sqrt{\frac{2\max(0,\log(c/C))}{G''(z)}},
\qquad G''(z)=\frac{1}{z(z-2)}.
```
Thus a fixed factor above the threshold already produces order $\sqrt m$ nonreal roots.

## Exact count by intervals

The poles of the rational factor $T_m/\prod_i q_i$ are $p_i=(2m-1)/i$. At $p_i$ the determinant has sign $(-1)^{m-i+1}$, and $T_m(0)>0$. Hence there is one simple root before the smallest pole and one between each consecutive pair. All roots $r_1<\cdots<r_m$ exceed one, since for $0\le y\le1$ the rational factor is at least $1-\sum_{k=m-1}^{2m-2}1/k>0$ (the sum decreases from $19/20$ at $m=4$). Negative $y$ cannot give a root of $P$ either. In $T_m(-x)$ all coefficients are positive by factorization, and the linear coefficient is $T_m(0)\sum_j1/r_j>1/m^2$ since $T_m(0)=(2-1/m)^{m-1}(1-1/m)>1$ and $r_j<2m$. Thus real roots correspond to negative $t$.

For every odd $j<m$ define
```math
M_j=\max_{r_j<y<r_{j+1}}(-T_m(y)/y).
```
On this interval the logarithm of the positive quantity being maximized has second derivative
$-\sum_k(y-r_k)^{-2}+y^{-2}<0$, using just $0<r_1<y$ for strictness. Its unique maximum is nondegenerate. For $\theta>0$ the interval gives two real roots counted with multiplicity exactly when $\theta/m^2\le M_j$. The other bounded intervals give none. For odd $m$ there is one additional root beyond $r_m$, since $-T_m/y$ increases from zero to infinity there by its logarithmic derivative. For even $m$ there is none. Consequently
```math
N_m=2\#\{j\text{ odd},\ j<m : M_j<\theta/m^2\}.
```
The first collision is at $m^2\min_j M_j$ whenever this lies in the allowed range.

## Locating the smallest maxima

Write $G(y)=\int_0^1\log|2-xy|\,dx$. For $y>2$,
```math
G(y)=\log2-1+\frac{y-2}{y}\log\frac{y-2}{2},\qquad
G'(y)=\frac{y+2\log((y-2)/2)}{y^2}.
```
The unique minimum on $[2,\infty)$ is at $z$, with $G(z)=\log\rho$ and second derivative as stated.

Each bounded interval above contains one pole $p_i$, with $i=m+1-j$. Uniformly in $i$, putting $s=i/m$ gives
```math
\log\frac{|T_m(p_i)|}{p_i}
=\log\left(\frac{(p_i/m)^{m-1}(i-1)!(m-i)!}{m p_i}\right)
=mG(2/s)+O(\log m).
```
Indeed the factorial estimate $\log k!=k\log k-k+O(\log(m+1))$ with $0\log0=0$ gives the rate $\log(2/s)-1+s\log s+(1-s)\log(1-s)$. This excludes poles outside any fixed neighborhood of $z$ from having $M_j=O(\rho^m)$, since $p_i=(1-1/(2m))2/s$ and $G$ grows at infinity.

Near $z$ the [reflected determinant formula](HALF-DENSITY-REAL-COUNT.md#the-determinant-on-the-real-ray) gives, uniformly with $v=2/y$ and $u=\pi((2m-1)/y-m)$,
```math
\frac{T_m(y)}{y e^{mG(y)}}=
\frac2y\left(\frac{v}{1-v}\right)^{-1/y-1/2}
\left[\left(1-\frac1y\log\frac{v}{1-v}\right)\sin u
-\frac\pi y\cos u\right]+O(m^{-1}).
```
Here the gamma arguments are $mv-1/y$ and $m(1-v)+1+1/y$, giving the displayed powers by Stirling. At $z$ the logarithm is $1+b=z/2$, so the sinusoid has amplitude $C$.

At poles the cosine term alone gives $M_j\ge c_0 e^{mG(p_i)}$ locally for a constant $c_0>0$. Thus $M_j=O(\rho^m)$ forces $|p_i-z|=O(m^{-1/2})$. Throughout any such window, uniformly for bounded $w_i=\sqrt m(p_i-z)$,
```math
M_j/\rho^m=C\exp(G''(z)w_i^2/2)+o(1).
```
Indeed the interval is contained between the neighboring poles, hence has width $O(1/m)$. Taylor expansion gives the stated exponential factor throughout it. For the matching lower bound, freeze the sinusoid coefficients at $z$. At the central pole its value is negative, and at the neighboring poles positive. Its negative minimum lies within half a period of the central pole. On the phase segment joining them the frozen sinusoid stays bounded away from zero, so the exact determinant stays negative there too. The minimum point therefore lies in the required interval.

There is an eligible pole within $O(1/m)$ of $z$ by taking the nearest index of the correct parity. This proves the minimum asymptotic. Finally, eligible indices have step two, so in any fixed $w$ interval of length $L$ their count is $L\sqrt m/z^2+O(1)$ by inverting $i=(2m-1)/p_i$. Count the indices where $C\exp(G''(z)w_i^2/2)<c$, sandwiching with $c\pm\epsilon$ and then taking $\epsilon\downarrow0$. Each lost interval contributes two nonreal roots, proving the limit including $c=C$.

## From the first collision to a positive fraction

Suppose $\theta_m^{1/m}\to R\in[0,1]$. Then
```math
\lim_{m\to\infty}N_m/m=\int_{\{y>2:\ e^{G(y)}<R\}}\frac{2}{y^2}\,dy.
```
Indeed on any compact subinterval of $(2,\infty)$ the pole lower bound and reflected formula give $\log M_j=mG(p_i)+O(1)$ uniformly. The interval width is $O(1/m)$ and $G'$ is bounded there. Eligible poles with weight $2/m$ converge by Riemann sums to the displayed density, of total mass one. Outside arbitrarily small neighborhoods of the at most two level crossings on the compact interval, the exponential comparison decides every interval. Exhaust the ray by compact intervals to conclude. When $R=0$ the first collision estimate already suffices.

For $R\le\rho$ the fraction is zero. For $\rho<R<2/e$ there are two crossings $y_-<y_+$ above two and the fraction is $2/y_- - 2/y_+$. For $2/e\le R\le1$ it is $1-2/y_+$, recovering the [ordinary parking limit](HALF-DENSITY-BOUNDARY.md) at $R=1$.

## Reproduce finite checks

Run `python3 verify_perturbation.py` in this directory. The [script](verify_perturbation.py) checks the six-car coefficient row after changing coordinates back, then uses integer Sturm chains at $\theta=c m^2(55692909/10^8)^m$. This rational base approximates $\rho$ for the finite tests only.

| Cars | c = 0.30 | 0.33 | 0.35 | 0.40 | 0.80 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 0 | 0 | 0 | 2 | 2 |
| 24 | 0 | 0 | 0 | 0 | 4 |
| 36 | 0 | 0 | 0 | 2 | 6 |
| 48 | 0 | 0 | 2 | 2 | 6 |
| 60 | 0 | 0 | 0 | 4 | 8 |

Entries count nonreal roots. The finite collision threshold depends on how close an eligible interval is to the minimum of $G$, so these rows need not be monotone down columns.
