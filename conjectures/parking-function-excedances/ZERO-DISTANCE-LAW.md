# A limiting distribution with infinite mean for scaled zero distances

Let $A$ be the reciprocal Airy transform and $P$ the limiting parking function of the [microscopic expansion](MICROSCOPIC.md). Count zeros with multiplicity. For zeros of $A$ at positive height $y$ define the scaled distance $y^2|\operatorname{Re}x|$. For $P$ use $y^2|\operatorname{Re}z|/32$ instead.

**Theorem (research draft).** Choose a zero uniformly from those at heights in $(T,T+1]$. For either function these scaled distances converge in distribution as $T\to\infty$ to the same probability measure $\nu$ on $[1/5,\infty)$. Its mean is infinite. More precisely,
```math
\int\min(s,a)\,d\nu(a)\ge \tfrac12\log s-O(1)\qquad(s\ge1).
```
In particular arbitrarily large fixed multiples of the inverse-square scale are exceeded by a positive lower proportion of the zeros. The distribution concerns the limiting entire functions. No simultaneous finite parking polynomial limit is used.

The [reciprocal-square Gaussian limit](RECIPROCAL-TAIL.md) sharpens this to $\nu((s,\infty))\sim 1/(2s)$ and proves smoothness of the density.

## A compact family of exponential sums

For positive odd integers $m$ put $\lambda_m=1/m^2$ and $c_m=(-i)^{(m-1)/2}m^{-3/2}$. Let $H$ be the closure of $v(t)=(e^{i\lambda_m t})_m$ in the product of unit circles, with uniform (Haar) probability measure. For $v\in H$ set
```math
F_v(w)=\sum_m c_m v_m e^{\lambda_m w}.
```
All these functions are entire by absolute local uniform convergence, and vary continuously on $H$ in this topology. The first term dominates in $\operatorname{Re}w\ge-1/5$ by the [odd-frequency bound](MICROSCOPIC.md#one-sided-exclusion-and-gaps). None is identically zero. Averaging over $H$ equals averaging along the flow over intervals of length tending to infinity, uniformly in the initial time, for any continuous observable. Indeed approximate by polynomials in finitely many coordinates and their conjugates by Stone–Weierstrass. Each monomial restricts to an exponential with constant frequency, with average zero unless it is identically one on the dense flow.

The expected zero measure of $F_v$ in coordinates $w=-a+ib$ has the form $\mu(da)\,db$ by translation invariance in $b$. Here $\mu$ is locally finite: on any compact set the counts are uniformly bounded by compactness and Rouché's theorem using a slightly larger boundary avoiding zeros of a subsequential limit. For any compactly supported continuous test function the weighted sum over zeros is continuous in $v$ by the same argument.

We will prove $\nu=2\pi\mu$ has mass one. This normalization needs proof since an approximation on compact sets alone could miss a proportion of roots escaping horizontally.

## A half-plane identity

Work in the right half-plane with $f_v(z)=F_v(-z)$ and put $U_v(z)=\log(2/|f_v(z)|)$. This is nonnegative because $\sum_m |c_m|<2$. For each $v$,
```math
U_v(z)=\mathcal P[U_v|_{i\mathbb R}](z)
+\sum_{f_v(\rho)=0}\log\left|\frac{z+\overline\rho}{z-\rho}\right|,
\tag{1}
```
where $\mathcal P$ denotes the half-plane Poisson integral. We give details to exclude an additional term from infinity.

Map the half-plane to the disk by $\zeta=(z-1)/(z+1)$. Divide $f_v/2$ by any finite product of disk Blaschke factors for its zeros. The quotient has modulus at most one by the maximum principle on circles tending to the unit circle. Thus each finite sum of the displayed Green functions is bounded by $U_v$. The increasing sum converges at any nonzero point of $f_v$ and is locally harmonic away from the zeros by Harnack convergence. After subtracting it from $U_v$ the logarithmic singularities cancel, giving a nonnegative harmonic remainder $h_v$.

This remainder has boundary values $U_v$ on the finite imaginary axis. To see this, the disk images $\alpha_j$ of the zeros satisfy $\sum_j(1-|\alpha_j|)<\infty$ by convergence at a fixed interior point and the disk factor formula. They accumulate only at the point $1$ corresponding to infinity because $f_v$ extends across the finite boundary and is nonzero there. The Green sum tends uniformly to zero on approach to each compact boundary arc away from $1$: use
```math
1-\left|\frac{\zeta-\alpha_j}{1-\overline{\alpha_j}\zeta}\right|^2
=\frac{(1-|\alpha_j|^2)(1-|\zeta|^2)}{|1-\overline{\alpha_j}\zeta|^2},
```
whose denominators are uniformly separated from zero near that arc.

The positive harmonic representation in the disk now gives $h_v=\mathcal P[U_v]+b_v\operatorname{Re}z$ with $b_v\ge0$. Indeed the representing measure is a weak limit of the values on concentric circles times normalized arc length, with bounded mass by the mean-value property. On arcs away from $1$ it has the continuous boundary density just proved. Any remaining mass at $1$ gives the indicated linear term by the disk Poisson kernel. See also the [Herglotz representation](https://www.math.ucla.edu/~mbonk/252a.1.16f/InvPro.pdf#page=54).

If $b_v>0$, then $|f_v(s+it)|\le2e^{-b_v s}$ for all $s>0$ and real $t$. Averaging $f_v(s+it)e^{i\lambda_m t}$ in $t$ isolates $c_m v_m e^{-\lambda_m s}$ by absolute convergence. Taking $\lambda_m<b_v$ and sending $s\to\infty$ contradicts this bound. Hence (1) holds.

## Mass and the first moment

For $0\le s\le1/5$ the dominant first term gives
```math
\mathbb E_H\log|f_v(s)|=-s.
```
Indeed divide by the first term and expand $\log(1+u)$ with $|u|$ uniformly below one. Every power of the remaining sum has mean zero since all frequency differences $\lambda_m-1$ for $m>1$ are strictly negative. In particular the expected Poisson integral in (1) is the constant $\log2$ by invariance.

Average (1) at $z=s>0$ using Tonelli on its nonnegative terms. For $a>0$,
```math
\frac12\int_{\mathbb R}\log\frac{(s+a)^2+t^2}{(s-a)^2+t^2}\,dt
=\pi(s+a-|s-a|)=2\pi\min(s,a),
```
by integrating $u/(u^2+t^2)$ first in $t$ and then for $|s-a|<u<s+a$. Reflection of height does not affect the intensity. Consequently
```math
-\mathbb E_H\log|f_v(s)|=2\pi\int\min(s,a)\,d\mu(a).
\tag{2}
```
For $0<s<1/5$ the left side is $s$ and all depths are at least $1/5$, proving $2\pi\mu(\mathbb R)=1$. This also proves finiteness of the average for every $s$.

Finally orthogonality of distinct frequencies gives
```math
\mathbb E_H |f_v(s)|^2
=\sum_{m\text{ odd}} m^{-3}e^{-2s/m^2}=O(1/s)
\qquad(s\ge1).
```
Compare the unimodal summand with its maximum and its integral, using $m=\sqrt s\,u$ in the integral. By concavity of the logarithm,
$\mathbb E_H\log|f_v(s)|\le\tfrac12\log\mathbb E_H|f_v(s)|^2$.
Equation (2) now proves the claimed truncated mean bound and hence infinite mean by monotone convergence.

## Transfer to the actual zeros

We prove the result for $A$ in any fixed interval length $b>0$. Let $g$ be continuous with compact support on the real line and let $k$ be a nonnegative continuous function of integral one supported on $[-1,1]$. For $t>0$ put $Y=(3t)^{1/3}$. By the [microscopic expansion](MICROSCOPIC.md), the zeros of
```math
w\mapsto A(iY+w/Y^2)/(2iY)
```
tested against $g(-\operatorname{Re}w)k(\operatorname{Im}w)$ have weighted sum differing by $o(1)$ from that for $F_{v(t)}$. Otherwise extract a subsequence of phases converging in $H$. Both functions converge locally uniformly to the same nonzero entire function, contradicting continuity of the weighted sum. This also bounds the number of roots in any fixed compact rescaled box uniformly at large heights.

For an actual zero $x=u+iy$ the test uses $w=Y^2(x-iY)$. On the support, or on the support of the replacements below,
```math
Y^2(y-Y)=y^3/3-t+O(Y^{-3}),\qquad
-Y^2 u=-y^2u+O(Y^{-3}).
```
These estimates follow from $y-Y=O(Y^{-2})$ and $u=O(Y^{-2})$. Uniform continuity and the compact box count thus permit replacing the weight by $g(-y^2u)k(y^3/3-t)$ at cost $o(1)$ per test.

Average in $t$ from $T^3/3$ to $(T+b)^3/3$, an interval of length $V\sim bT^2$. The model average tends to $\int g\,d\mu$ by the compact flow argument. In the actual sum the integral of $k$ gives one except within one unit of the two endpoints in cubic coordinates. The endpoint errors are $O(1)$ before division by $V$ by the same local count. We conclude
```math
\frac1V\sum_{T<y\le T+b}g(-y^2u)\longrightarrow\int g\,d\mu.
```
The [height count](CHERNOFF-LOCAL.md) gives $V/(2\pi)+o(V)$ zeros there. The one-sided exclusion gives $u<0$ eventually. Thus the empirical probability measures converge on compact tests to $2\pi\mu$, and the mass identity upgrades this to weak convergence on the whole line. For $P$ use conjugation and $z=-2^{5/3}x$, giving the distance multiplier  $(2^{5/3})^3=32$.

## Finite approximations to the distribution

One can also obtain $\nu$ from ordinary polynomials. Truncate the odd frequencies at an odd integer $M\ge3$ and let $Q$ be the least common multiple of $m^2$ for odd $m\le M$. Define
```math
p_M(X)=\sum_{m\le M,\ m\text{ odd}} c_m X^{Q/m^2-Q/M^2}.
```
Give each root $\xi$ mass $1/Q$ at $-Q\log|\xi|$. These finite measures converge weakly to $\nu$. Indeed the truncated flow is periodic of period $2\pi Q$, and with $X=e^{w/Q}$ each root gives one zero per period after removal of a nonvanishing exponential. Therefore the finite measure equals $2\pi$ times the averaged horizontal zero intensity. Truncated sums converge uniformly on compacts uniformly in the phases. The same compactness argument for weighted zeros gives convergence on compact tests, and the total mass $1-M^{-2}$ tends to one. As a check, the first moment of this finite measure is exactly $(3/2)\log M$ by the product of roots and $|c_M|=M^{-3/2}$.

Run [verify_zero_distance.py](verify_zero_distance.py) with `python-flint==0.9.0` installed. It isolates the roots after removing a common power from all exponents for $M=3,5$, accounting for 8 and 216 roots respectively. Ball arithmetic checks the support bound and the first moment to absolute error below $10^{-20}$. The infinite-mean conclusion uses (2), since divergent first moments of finite approximations alone would not prove it.
