# A change in the critical window at $r\asymp n^{4/5}$

Let $m=n-r$ cars park on $n$ spaces. Assume $r=o(n)$ and
```math
\gamma_n=\frac{r^{5/2}}{n^2}\longrightarrow\gamma\in(0,\infty].
```
Write $s_n$ for the real solution of $\lambda_n(s_n)=1$ where
```math
\lambda_n(s)=\sum_{i=1}^m \frac{e^s}{i+(n-i)e^s}.
```
The solution exists uniquely for large $n$ and $s_n\sim 2r/n$. We use the exact center throughout.

**Theorem (research draft).** For $t=\exp(s_n+z/\sqrt r)$ we have locally uniformly in the complex plane
```math
\sqrt r\,\frac{E_{m,n}(t)}{\prod_{i=1}^m(i+(n-i)t)}\longrightarrow e F_\gamma(z).
```
The function $F_\gamma$ is specified for real $z$ by
```math
F_\gamma(z)=\mathbb E\left[(-G-z/2)_+\,
\mathbf1\left\{G+z/2+\sup_{u\ge0}(B_u+zu/2-\gamma u^2)\le0\right\}\right],
```
where $G$ is standard normal and $B$ is independent standard Brownian motion. For $\gamma=\infty$ take the supremum to be zero. In that case $F_\infty(z)=\phi(z/2)-(z/2)\Phi(-z/2)$ with standard normal density and distribution function, as in the [fixed-density window](FIXED-DENSITY-WINDOW.md). For finite $\gamma$ the earlier spots contribute a nontrivial parabolic barrier. In particular $F_\gamma(0)<F_\infty(0)=1/\sqrt{2\pi}$ since even $B_1-\gamma$ has positive probability of exceeding any given positive deficit. For background on this Brownian process see [Groeneboom, Brownian motion with a parabolic drift and Airy functions](https://doi.org/10.1007/BF00343738).

Every $F_\gamma$ has infinitely many zeros and none on the real axis. For finite $\gamma$ it has order three and $\Theta(R^3)$ zeros in $|z|\le R$ as $R\to\infty$, counted with multiplicity. For each fixed limiting zero of multiplicity $k$, exactly $k$ rescaled polynomial roots converge to it locally, with multiplicity. In particular
```math
\sqrt r\min_{E_{m,n}(t)=0}|\log t-s_n|\longrightarrow
\min_{F_\gamma(z)=0}|z|\in(0,\infty)
```
using the principal logarithm. This distance is measured from the finite transition center. The [distance from one](SURPLUS-ZERO-FREE.md) is a different question.

## Separating the last block

Put $h=r/n$. We have $\lambda_n(0)=1-h$, $\lambda_n'(0)\to1/2$ by summing $i/n^2$, and uniformly bounded second derivatives near zero. Strict monotonicity and Taylor expansion give the assertion about $s_n$. Also $1/\sqrt r=o(h)$ under the hypotheses.

For real $z$ use independent row preferences with probabilities proportional to $t^{\mathbf1_{j>i}}$. Write $J$ for the count in the last $r$ spots, and $T_k$ for the count in spots $m-k+1,\ldots,m$, with $T_0=0$. Conditional on the terminal labels and all nonterminal preferences, the terminal choices are uniform independent. Hence the ratio on the left before multiplication by $\sqrt r$ equals
```math
\mathbb E\left[b_r(J)\mathbf1\{J-r+\max_{0\le k\le m}(T_k-k)\le0\}\right],
\qquad b_r(j)=\left(1-\frac{j}{r+1}\right)_+(1+1/r)^j.
```
Indeed the [circular count](HALF-DENSITY.md#exact-summation-over-the-terminal-spaces) gives $b_r$ for the first $r$ suffix tests and the maximum gives the remaining tests.

With $s=\log t$ and $d_i=i+(n-i)t$, summing the loads gives
```math
\mathbb E J=r\lambda_n(s),\qquad
\mathbb E T_k=k\lambda_n(s)-(t-1)\sum_{i=m-k+1}^m\frac{i-m+k}{d_i}.
```
Here $\sqrt r(\lambda_n(s)-1)\to z/2$, and the subtracted term is $(1+o(1))h k(k+1)/n$ uniformly, since $d_i/n\to1$ uniformly and $t-1\sim2h$. Thus for $k=\lfloor ru\rfloor$ and finite $\gamma$ the drift $(\mathbb E T_k-k)/\sqrt r$ converges uniformly on bounded intervals to $zu/2-\gamma u^2$. This balance of quadratic drift and fluctuations produces the exponent $4/5$.

## Fluctuations and the tail of the barrier

For any fixed $A>0$, jointly,
```math
\left(\frac{J-\mathbb E J}{\sqrt r},
\frac{T_{\lfloor ru\rfloor}-\mathbb E T_{\lfloor ru\rfloor}}{\sqrt r}:0\le u\le A\right)
\Longrightarrow (G,B_u:0\le u\le A)
```
with linear interpolation. Indeed disjoint blocks of lengths $O(r)$ have covariances $O(r^2/n)=o(r)$ by summing the row probabilities in products. Variances equal the expected counts up to the same error and the loads converge uniformly to one. The bounded independent row contributions give the multivariate central limit theorem for fixed increments. For a block of length $l\ge1$ its centered count has fourth moment $O(l+l^2)$ by expansion over independent rows. After interpolation the fourth moment of a scaled increment is therefore $O(|u-v|^2)$, using linearity within a mesh cell and splitting at grid points. This gives tightness.

We record a bound also used for complex arguments. For independent rows with probabilities at most $C/n$ per spot, the largest absolute centered count $W$ of initial segments of any ordered block of length at most $2L$ satisfies
```math
\mathbb P(W>x)\le C'\exp(-c\min(x^2/L,x)).
```
This follows by optimizing the [signed partial sum exponential estimate](MESOSCOPIC.md#estimating-the-maximum), which only needs the expected count in the block to be $O(L)$.

For fixed bounded real $z$, on $L\le k\le\min(2L,m)$ with $L\ge Ar$ and $A$ sufficiently large, the drift is at most $-c hL^2/n$ by the mean formula and $\inf\gamma_n>0$ eventually. The probability that $T_k-k>0$ somewhere in that block is at most $C\exp(-c\gamma_n^2(L/r)^3)$ by the maximal estimate. Summing on dyadic blocks makes the omitted tail uniformly negligible as $A$ grows. For $\gamma=\infty$ the same bound applies from any fixed $L\ge\epsilon r$ for large $n$, while on $[0,\epsilon r]$ the positive part of the scaled drift is $O(\epsilon)$ and tightness controls the fluctuations. Thus the scaled maximum converges to zero in that case.

For finite $\gamma$ the limiting maximum is finite almost surely by quadratic drift. Independence and the continuous normal law give zero probability to equality in the limiting indicator. Finally $\sqrt r b_r(J)$ has uniformly bounded second moments since it is bounded by $e(1+|J-r|)/\sqrt r$, and $(1+1/r)^J\to e$ in probability. Joint convergence and uniform integrability give the real limit.

## Complex convergence and growth

Fix $R\ge1$ and $|z|\le R$. The constants below are independent of $R$ once $n$ is sufficiently large depending on $R$, and may depend on a fixed eventual lower bound $\gamma_n\ge\gamma_0>0$. For tests using only the last $l$ spots merge their complement in each row. Taking absolute values of the grouped complex probabilities gives a positive product law multiplied by a factor at most
```math
\exp(C R^2 l/r).
```
To see this start with real tilt $|t|$ and write $p$ for a row's hit probability and $B$ for its excedance indicator. The row factor is
```math
\frac{p+(1-p)|\mathbb E(e^{i\theta B}\mid\text{miss})|}{|\mathbb E e^{i\theta B}|},
\qquad \theta=\operatorname{Im}z/\sqrt r.
```
For a Bernoulli parameter $x$ the modulus is $\sqrt{1-4x(1-x)\sin^2(\theta/2)}$, within $O(\theta^2)$ of one and Lipschitz in $x$ with constant $O(\theta^2)$. The conditional parameter differs by at most $p$, so the factor is $1+O(p\theta^2)$, including $p=1$ by omission of the miss term. Sum over rows using $p\le Cl/n$. Under the normalized absolute law each singleton in the block has probability within relative $O(R^2/r)$ of the real one. The last $r$ spots remain uniform within each row given a terminal hit when $l\ge r$.

It follows that under any such law $|\mathbb E J-r|\le C R\sqrt r$ and $\mathbb E b_r(J)^2\le C(1+R)^2/r$. Also for $k\le l-r$,
```math
\mathbb E T_k-k\le C R k/\sqrt r-c h k^2/n,
```
since $R^2/r\le R/\sqrt r$ eventually. Let $L_0=\lceil A R r\rceil$ with a sufficiently large constant $A$. Truncate the tests at $r+L_0$, then telescope by doubling $L$ from $L_0$ until $m$, capping at $m$. For the initial truncation the scaled complex mass is bounded by $C(1+R)\exp(C R^2(1+L_0/r))$ using $b_r$. At each doubling use $l=r+\min(2L,m)$. For a word lost in this step the terminal tests passed, so $J\le r$ and $T_k>k$ somewhere between $L$ and $2L$. The latter event ignores the exact terminal positions. We may therefore integrate them out, obtaining a factor $b_r(J)$ inside the absolute-law expectation. Cauchy–Schwarz and the same maximal estimate bound the scaled mass of this step by
```math
C(1+R)\exp\left(CR^2(1+2L/r)-c\gamma_0^2(L/r)^3\right).
```
Choosing $A$ large makes the tail summable uniformly in $R$. This proves a bound $C\exp(C R^3)$ for the scaled transform on each disk for all sufficiently large $n$.

The denominators have no zeros there eventually. Normal family compactness and the real limit give locally uniform convergence to an entire function with the same growth bound. In particular the probability formula for real arguments determines its unique analytic continuation without using a complex-valued barrier.

## The cubic rate for the limiting function

Suppose $0<\gamma<\infty$. For $x>0$ put $q=x/2$ and $b=q/(2\gamma)$. The process in the barrier is a normal starting value of mean $q$ and variance one, followed by Brownian motion with drift $q-2\gamma u$. Change to a law under which the start has mean zero and the drift is zero until $b$, keeping the original drift thereafter. Under this new law write $Y_u$ for the process. On $[0,b]$, $Y_u=G+B_u$. The likelihood ratio of the original law to the new one is
```math
\exp\left(2\gamma\int_0^b Y_u\,du-\frac{q^2}{2}-\frac{q^3}{12\gamma}\right).
```
Indeed the random log term is $qG+\int_0^b(q-2\gamma u)\,dB_u$, giving the displayed integral by parts. The deterministic term is minus half the sum of $q^2$ and the integral of the squared drift $\int_0^b(q-2\gamma u)^2du$. The Gaussian change of law follows directly by exponential tilting of joint normal variables: the stochastic integral has covariance $\int_0^{\min(u,b)}(q-2\gamma v)dv$ with $B_u$, which adds exactly the missing mean path and preserves covariances.

On survival $Y_u\le0$ so the random log term is nonpositive. The remaining weight $(-G)_+$ is integrable. For a matching lower bound require $Y$ to stay in $[-3,-1]$ until $b$ and survive thereafter. The first event costs at most an exponential in $1+b$ in reciprocal probability. Start in $[-2.25,-1.75]$ and on each unit interval stay in the wider strip and return to this inner interval. Each step has uniformly positive probability by the positive Brownian probability of a uniform tube about a linear path to the center, with compactness over starting positions. A fractional last interval only needs confinement. From any endpoint at most $-1$, future survival has probability bounded below by $\mathbb P(\sup_{v\ge0}(B_v-\gamma v^2)\le1)>0$. For positivity, keep $|B|\le1/2$ to a large fixed time $T$ and use independent future increments: the boundary then dominates $1/2+2\gamma T v$ at elapsed time $v$, which has crossing probability less than one by the exponential martingale inequality. On this restricted event $(-G)_+\ge1$ and the random log term is at least $-6\gamma b$. Hence
```math
\log F_\gamma(x)=-x^3/(96\gamma)-x^2/8+O_\gamma(1+x)\qquad(x\to+\infty).
```
All real arguments give positive values by finiteness of the supremum and independence of $G$. On the negative axis $F_\gamma(-x)\sim x/2$ by dominated convergence, since the supremum decreases and is bounded by that at zero.

## Zeros

The cubic real decay implies order at least three: if the entire function had smaller order, the zero-count conclusion below would contradict Jensen's formula. To prove the count, use $R^{-3}\log|F_\gamma(Rz)|$ as $R\to\infty$. It is locally bounded above by the growth estimate, and at zero tends to zero. Jensen's formula gives $O(R^3)$ zeros in the radius-$R$ disk. If a subsequence had $o(R^3)$ zeros there, the [disk factor argument](MESOSCOPIC.md#counting-zeros-by-the-change-of-curvature) would give a harmonic limit after removing the interior zeros on a slightly smaller disk, with the removed normalized logarithms tending to zero in $L^1$ on compact real subintervals. This would force the harmonic restriction to agree with $-(x_+)^3/(96\gamma)$, by the two real rates. Its third derivative jump rules this out. This proves the count and order.

For $\gamma=\infty$ the [Gaussian window proof](FIXED-DENSITY-WINDOW.md#complex-convergence-and-root-locations) gives infinitely many simple nonreal zeros. In either case locally uniform convergence and Rouché's theorem give the multiplicity claim on isolating disks and exclude any roots on compact sets away from the limiting zeros. This yields the stated nearest-distance limit.

## Finite checks

Run `python3 verify_critical_surplus.py`. The [verifier](verify_critical_surplus.py) compares the terminal-block decomposition at $t=3/2$ with direct weighted word enumeration and checks the exact mean deficit and its quadratic bounds using rational arithmetic for all $1\le m<n\le7$. These finite checks do not certify the limiting argument.
