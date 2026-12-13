# Complex zeros of the Chernoff density and the parking limit

Let $D(q)$ be the Brownian boundary derivative in the [parabolic parking window](PARABOLIC-WINDOW.md). Write $N_f(R)$ for the number of zeros of an entire function $f$ in $|z|\le R$, with multiplicity.

**Theorem (research draft).** For the Brownian function, the parking limit $P(z)=eD(z/2)/2$, and the entire continuation of the Chernoff density $p(t)=D(2t)D(-2t)/2$,
```math
N_D(R)\sim\frac{R^3}{12\pi},\qquad
N_P(R)\sim\frac{R^3}{96\pi},\qquad
N_p(R)\sim\frac{4R^3}{3\pi}.
```
All zeros of each function lie in a vertical strip. For every fixed $\epsilon>0$, only $O_\epsilon(R)$ of the zeros counted in each disk have $|\operatorname{Re}z|\ge\epsilon$. In particular almost all zeros approach the imaginary axis in absolute horizontal distance.

The [local counting theorem](CHERNOFF-LOCAL.md) gives an $O(R\sqrt{\log R})$ remainder in all three disk counts and controls shrinking height intervals. In each unit height interval at height $T$, all but a vanishing proportion of the zeros lie within $(\log T)^2/T^2$ of the imaginary axis.

The [recurrence theorem and certificate](CHERNOFF-BAND.md) show that the exceptional count is genuinely of linear order for a fixed positive distance from the axis. In the parking coordinate, simple zeros recur with bounded vertical gaps even in $1.26442<\operatorname{Re}z<1.28744$.

For the finite parking polynomials the count applies in **iterated limits**. In the notation of the parabolic window, first take $n\to\infty$ with $\sqrt n=o(r)$ and $r=o(n^{4/5})$, counting roots in $|\sqrt L(\log t-s_n)|\le R$. At each radius avoiding zeros on the limiting circle this count eventually equals $N_P(R)$. Then take $R\to\infty$. No rate of simultaneous growth of $R$ with $n$ is asserted.

## The reciprocal Airy integral

By [Groeneboom, Lalley and Temme, equations (3.6)–(3.8)](https://arxiv.org/pdf/1305.6053#page=8), with $x=-2^{-2/3}q$,
```math
D(q)=2^{2/3}e^{x^3/3} A(x),\qquad
A(x)=\frac1{2\pi i}\int_{-i\infty}^{i\infty}\frac{e^{-xw}}{\operatorname{Ai}(w)}\,dw.
```
Indeed use their time $-q/2$ and substitute $w=i2^{-1/3}v$ in the Fourier integral. The identity extends from the real line since the reciprocal Airy factor decays like a polynomial times $\exp(-c|w|^{3/2})$ on this contour. In particular the functions have growth bounded by $C\exp(C|q|^3)$ after increasing $C$.

We use the [Airy expansions, DLMF 9.7.5 and 9.7.9](https://dlmf.nist.gov/9.7) and the [negative zeros and derivative asymptotics, DLMF 9.9](https://dlmf.nist.gov/9.9). All powers below use the principal branches unless a parametrization fixes them.

## The residue side

Write $-a_j$ for the Airy zeros, $0<a_1<a_2<\cdots$. For $\operatorname{Re}x<0$,
```math
A(x)=\sum_{j\ge1}\frac{e^{a_j x}}{\operatorname{Ai}'(-a_j)}.
```
To justify closing to the left, take semicircles of radii $T$ with $2T^{3/2}/3+\pi/4$ an odd multiple of $\pi/2$. Outside a fixed small angle about the negative real axis the reciprocal is $O(T^{1/4}e^{-cT^{3/2}})$ on the left semicircle by the single-exponential expansion. Inside that angle put $w=-T e^{i\theta}$ and $\zeta=2T^{3/2}e^{3i\theta/2}/3$. The oscillatory expansion gives
```math
\operatorname{Ai}(w)=\pi^{-1/2}(-w)^{-1/4}
\big(\sin(\zeta+\pi/4)+O(T^{-3/2}e^{|\operatorname{Im}\zeta|})\big).
```
For $|\operatorname{Im}\zeta|\ge1$ the sine has modulus at least a constant times $e^{|\operatorname{Im}\zeta|}$. Otherwise the real phase differs from its central value by $O(T^{-3/2})$, so the same bound holds by the choice of radii. For each fixed $x$ in this half-plane take the angle small enough that $|e^{-xw}|\le e^{-c_x T}$ there. This proves the residue formula. The series converges absolutely and uniformly on $\operatorname{Re}x\le-\delta<0$ since $a_j\asymp j^{2/3}$ and $|\operatorname{Ai}'(-a_j)|\asymp a_j^{1/4}$.

The first term dominates uniformly as $\operatorname{Re}x\to-\infty$. Moreover $A$ has only $O_\delta(R)$ zeros in $|x|\le R$, $\operatorname{Re}x\le-\delta$. Indeed choose $M>\delta$ so the first term dominates the remaining sum by a factor of two throughout $\operatorname{Re}x\le-M$. At centers $-M+iy$ this gives a uniform positive lower bound. Jensen's formula on disks of radius $M-\delta/2$ gives a uniform count on radius $M-3\delta/4$ by the series bound. The latter disks with sufficiently small fixed vertical spacing cover the strip $-M\le\operatorname{Re}x\le-\delta$ and only $O_\delta(1+R)$ disks are needed.

## The saddle side

For each fixed $\delta>0$ we show uniformly as $|x|\to\infty$, $\operatorname{Re}x\ge\delta$,
```math
e^{x^3/3}A(x)=2x(1+o(1)).
```
Make the substitution $w=v^2$ and deform the two rays $\arg v=\pm\pi/4$ to the upward vertical line $\operatorname{Re}v=\operatorname{Re}x$. There are no poles in the open right half-plane. The required estimate on $v=a+ib$, $a\ge\delta$, is
```math
\frac1{\operatorname{Ai}(v^2)}
=2\sqrt\pi\,v^{1/2}e^{2v^3/3}(1+O_\delta(|v|^{-3})).
```
Away from the imaginary axis this is the usual exponential expansion. Close to the upper imaginary axis apply the oscillatory expansion above with $(-v^2)^{1/2}=-iv$. Its phase before adding $\pi/4$ is $2iv^3/3$, whose imaginary part is $2(a^3-3ab^2)/3\le-c\delta |v|^2$ in a sufficiently small angular neighborhood. Thus one exponential dominates and gives the same prefactor and error. Conjugation covers the lower side.

For the deformation join the line to the rays at heights $\pm T$ by horizontal segments. For fixed $x=a_0+i b_0$ and $a_0\le a\le T$ the real part of $2v^3/3-xv^2$ there is at most
$-(4a/3-a_0)T^2+2|b_0|aT$, which tends uniformly to minus infinity at least quadratically. This justifies the contour change.

Now set $v=x+iu$ for real $u$. The exponent after multiplication by $e^{x^3/3}$ is exactly $-xu^2-2iu^3/3$. With $X=|x|$, the range $|u|>X/2$ contributes exponentially little by the Gaussian bound $e^{-\delta u^2}$ and the reciprocal estimate (enlarging its bound on a compact set). On $|u|\le X/2$ the Airy error contributes $O_\delta(X^{-3/2})$ after including the factor $v^{3/2}$ from the Jacobian. Thus the main term is
```math
\frac{2x^{3/2}}{\sqrt\pi}
\int_{-X/2}^{X/2} e^{-xu^2}(1+iu/x)^{3/2}e^{-2iu^3/3}\,du.
```
Replacing the two factors after the Gaussian by one costs $O_\delta(X^{-1})$ **inside** the integral. Indeed write their product minus one as $u H(u)$ and integrate by parts using $(e^{-xu^2})'=-2xu e^{-xu^2}$. The removable value at zero is taken by continuity. Both $H$ and $H'$ are bounded by a fixed polynomial in $|u|$ uniformly on this range, by differentiating the smooth factors twice and using $|1+iu/x|\ge1/2$. Boundary terms are exponentially small. The full Gaussian integral is $\sqrt\pi/\sqrt x$, proving the claimed uniform asymptotic. In particular for every $\delta>0$ only finitely many zeros occur in $\operatorname{Re}x\ge\delta$.

## Counting zeros

The two half-plane estimates give the strip and exceptional-count conclusions by the linear substitutions above. They also give for $\operatorname{Re}q\ne0$
```math
\frac{\log|D(Rq)|}{R^3}\longrightarrow
U(q)=\begin{cases}
0 & \operatorname{Re}q\le0,\\
-\operatorname{Re}(q^3)/12 & \operatorname{Re}q>0.
\end{cases}
```
On the left $D(Rq)\sim-2Rq$ and on the right the residue contribution to the logarithm is only $O_q(R)$. The logarithms are subharmonic, locally bounded above after scaling, and at zero converge to zero since $D(0)>0$. [Subharmonic compactness](ZERO-DENSITY.md) and the almost-everywhere limit therefore give convergence in $L^1_{\rm loc}$.

Taking distributional Laplacians and dividing by $2\pi$ now gives local weak convergence of $R^{-3}\sum_{D(q)=0}\delta_{q/R}$ to the measure on $iy$ with density $y^2/(8\pi)$ in $dy$. Indeed the potential is continuous across the axis and its right horizontal derivative minus its left one is $y^2/4$. The unit circle has zero measure, so integrating from $-1$ to $1$ gives $1/(12\pi)$. The remaining constants follow from $N_P(R)=N_D(R/2)$ and $N_p(R)=2N_D(2R)$.

## Numerical consistency checks

With [mpmath](https://mpmath.org/) installed, run `python3 verify_chernoff.py`. The [script](verify_chernoff.py) compares direct Fourier quadrature with the first 80 residues at $x=-2+i$ and with a truncated parabolic contour at $x=2+i$. These are numerical checks of the integral representations at two points. They do not bound the truncation errors rigorously or certify the asymptotic zero count.
