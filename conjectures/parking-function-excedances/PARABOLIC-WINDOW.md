# A parking limit linked to Chernoff's distribution

Let $m=n-r$ cars park in $n$ spaces. Assume $\sqrt n=o(r)$ and $r=o(n^{4/5})$. Put
```math
h=r/n,\qquad L=(n^2/r)^{2/3},\qquad
\sum_{i=1}^m\frac{e^{s_n}}{i+(n-i)e^{s_n}}=1.
```
Use the [finite center](CRITICAL-SURPLUS.md) $s_n\sim2h$. We have $r=o(L)$, $L=o(n)$, $hL^{3/2}/n=1$, and $h\sqrt L\to\infty$.

**Theorem (research draft).** Let $B$ be standard Brownian motion and define, for real $q$,
```math
D(q)=\lim_{x\downarrow0}\frac1x\mathbb P\left(\sup_{u\ge0}(B_u+qu-u^2)\le x\right).
```
For $t=\exp(s_n+z/\sqrt L)$ we have locally uniformly for complex $z$,
```math
\sqrt L\,\frac{E_{m,n}(t)}{\prod_{i=1}^m(i+(n-i)t)}
\longrightarrow \frac e2 D(z/2).
```
The limit uses the unique entire continuation of $D$. It is positive on the real line, has order three and has $\Theta(R^3)$ zeros in $|z|\le R$ as $R\to\infty$. Each fixed isolated zero attracts its multiplicity of rescaled roots. In particular, with the principal logarithm,
```math
\min_{E_{m,n}(t)=0}|\log t-s_n|
\sim (r/n^2)^{1/3}\min_{D(z/2)=0}|z|.
```

The [closest-pair certificate](CHERNOFF-NEAREST.md) isolates two simple zeros attaining this minimum and encloses the minimum between $9.52930803828041082022$ and $9.52930803828041082024$.

There is a direct interpretation of the product of the limits on opposite sides of the center. If $p$ denotes the density of the location of the maximum of two-sided Brownian motion minus $u^2$, then
```math
D(z/2)D(-z/2)=2p(z/4)\qquad(z\in\mathbb R).
```
Indeed [Groeneboom, Lalley and Temme, equations (3.7)–(3.8)](https://arxiv.org/pdf/1305.6053#page=8) identify their function $\phi(t)$ as $e^{-2t^3/3}D(-2t)$ and the density as $\phi(t)\phi(-t)/2$. Starting at time $t$ at height $-x$ gives increments $B_u-2tu-u^2$, explaining both the sign and the scaling. We derive the boundary derivative below without needing a formula for the density.

The [complex zero count](CHERNOFF-ZEROS.md) sharpens the cubic bound to $R^3/(96\pi)$ asymptotically for the limiting parking function $eD(z/2)/2$ and shows concentration near the imaginary axis.

## Start with a finite portion of the street

Fix real $z$, put $q=z/2$, and use independent preferences with row weights $t^{\mathbf1_{j>i}}$. Let $S_k$ count preferences in the last $k$ spots. For $A>1$ first check only the inequalities $S_k\le k$ through $l=\lfloor AL\rfloor$. The mean calculation in the [critical window](CRITICAL-SURPLUS.md#separating-the-last-block) gives
```math
\mathbb E S_k=k\lambda_n(\log t)-(1+o(1))h(k-r)_+((k-r)_++1)/n,
\qquad \sqrt L(\lambda_n(\log t)-1)\to q.
```
Thus for $k=\lfloor uL\rfloor$ the centered-at-capacity process $(S_k-k)/\sqrt L$ has limiting drift $qu-u^2$ uniformly on $[0,A]$.

Fix $0<\epsilon<1$, $K=\lfloor\epsilon L\rfloor$. In each row replace every singleton probability in the last $K$ spots by the row maximum on that block, or every one by the row minimum. Keep probabilities on the next $l-K$ spots fixed and adjust the outside category to preserve the row sum. These replacements are feasible since $l=o(n)$ and the probabilities are $O(1/n)$. Increasing terminal masses by moving from outside all the tests can only decrease success, so the maximum and minimum replacements give lower and upper bounds respectively.

Under either replacement write $J=S_K$. The maximum gives mean $K\lambda_n(\log t)$. For the minimum one subtracts
```math
K(t-1)\sum_{i=n-K+1}^m\frac{1}{i+(n-i)t}
=(2+o(1))hK(K-r)/n
```
for large $n$. Consequently $(J-K)/\sqrt L$ tends to a normal variable $Y$ with variance $\epsilon$ and mean $a\epsilon$, where $a=q$ for the maximum and $a=q-2\epsilon$ for the minimum. The subsequent increments $(S_{K+\lfloor vL\rfloor}-J-\lfloor vL\rfloor)/\sqrt L$ converge jointly to an independent Brownian motion plus $(q-2\epsilon)v-v^2$ on $[0,A-\epsilon]$. The rounded endpoints may be interpolated. Indeed disjoint counts have covariance $O(L^2/n)=o(L)$ and each variance differs from its mean by $O(L^2/n)$. The bounded row central limit theorem and fourth-moment tightness argument of the [critical window](CRITICAL-SURPLUS.md#fluctuations-and-the-tail-of-the-barrier) apply unchanged to these modified probabilities, which remain $O(1/n)$ on the tested spots.

Given the terminal labels and the outside choices, the conditional probability of passing the first $K$ tests is
$b_K(J)=(1-J/(K+1))_+(1+1/K)^J$ by the [circular count](HALF-DENSITY.md#exact-summation-over-the-terminal-spaces). The remaining tests depend only on $J$ and the subsequent counts. The variables $\sqrt L b_K(J)$ are bounded in second moment for fixed $\epsilon$, and converge in distribution jointly with the increments to $e(-Y)_+/\epsilon$. The probability of equality at the limiting barrier is zero by independence and continuity of the normal law.

Write $H_{d,T}(x)=\mathbb P(\sup_{0\le v\le T}(B_v+dv-v^2)\le x)$, allowing $T=\infty$. With $\varphi_\epsilon$ the centered normal density of variance $\epsilon$, the two limiting scaled bounds are
```math
I_A(a)=\frac e\epsilon\int_0^\infty x\varphi_\epsilon(x+a\epsilon)
 H_{q-2\epsilon,A-\epsilon}(x)\,dx.
```
They differ by $O_q(\epsilon)$ uniformly in $A$: the derivative in $a$ of the density is $-(x+a\epsilon)\varphi_\epsilon(x+a\epsilon)$, so the derivative of the integral including its prefactor is bounded for bounded $a$. Sending $A$ to infinity gives $I_\infty(a)$ by dominated convergence.

## Why the factor is e/2

Consider $H_{q,\infty}(x)$ with $x>0$. On $[0,\epsilon]$ bound the instantaneous drift $q-2u$ above and below by the constants $q$ and $q-2\epsilon$, keeping the later instantaneous drift unchanged. Coupling by the same Brownian path brackets survival between the two resulting probabilities. For initial distance $x$ below the boundary and constant upward drift $a$, the density of surviving to distance $y>0$ at time $\epsilon$ is
```math
e^{a(x-y)-a^2\epsilon/2}
[\varphi_\epsilon(y-x)-\varphi_\epsilon(y+x)].
```
This follows by reflection at zero for zero drift and the endpoint Gaussian likelihood for constant drift. Multiply by $H_{q-2\epsilon,\infty}(y)$ and integrate. After division by $x$ and passage to $x\downarrow0$ the density becomes $2y\varphi_\epsilon(y+a\epsilon)/\epsilon$ by differentiation, dominated for fixed $\epsilon$ by a polynomial times a Gaussian with enlarged variance. Thus the lower and upper limits of $H_{q,\infty}(x)/x$ are bracketed by $(2/e)I_\infty(a)$ for the same two $a$. Their gap tends to zero. This proves existence of $D(q)$ and identifies the scaled parking limit once the omitted tests are controlled. It also proves strict positivity by fixing any $\epsilon$ and using that the future supremum is finite almost surely, so the lower integral is positive.

## Uniform bounds including complex weights

Fix $R\ge1$ and $|z|\le R$. Constants below are absolute for $n$ sufficiently large depending on $R$. For events through suffix length $l$ group each row by its last $l$ spots and one outside category. As in the [complex estimate](CRITICAL-SURPLUS.md#complex-convergence-and-growth), taking absolute masses gives a product probability law times a factor at most $\exp(CR^2 l/L)$. Indeed the phase angle is at most $R/\sqrt L$, so the absolute row total differs from one by $O((l/n)R^2/L)$ using the Bernoulli modulus formula there. The normalized singletons differ by relative $O(R^2/L)$ from the probabilities at $|t|$.

There is no longer a uniform terminal block of length $L$ in every row. To recover the required prefactor, put $K_0=\lfloor L\rfloor$ and assume $l\ge K_0$. Split off from each row its minimum singleton mass on the last $K_0$ spots at each of those spots. Independently select components and let $U$ count the uniform hits so obtained. Its mean is
```math
K_0+O(R\sqrt L)+O(hL^2/n)+O(R^2)=K_0+O(R\sqrt L)
```
by the minimum calculation above at the real tilt, since $hL^{3/2}/n=1$. Its variance is $O(L)$. Given the component choices and all other preferences, passing the first $K_0$ tests requires the uniform hits alone to pass. Thus its conditional probability is at most $b_{K_0}(U)$ with second moment $O((1+R)^2/L)$. All counts $S_k$ for $k\ge K_0$ are already determined by the revealed data.

For $k\le l$ the normalized absolute-law mean satisfies
```math
\mathbb E S_k-k\le C R k/\sqrt L-c h(k-r)_+^2/n.
```
Take $M\ge A L$ with $A\ge C_0(1+R)$ for a sufficiently large constant $C_0$. On $M\le k\le l=\min(2M,n)$ the drift is at most $-c' h M^2/n$. The [maximal centered count bound](CRITICAL-SURPLUS.md#fluctuations-and-the-tail-of-the-barrier) gives probability at most $C\exp(-c(M/L)^3)$ of any violation there, since $h^2 M^3/n^2=(M/L)^3$. By Cauchy–Schwarz with the uniform-hit bound, the modulus of the complex mass lost by increasing the cutoff from $M$ to $l$, multiplied by $\sqrt L$, is at most
```math
C(1+R)\exp(CR^2 M/L-c(M/L)^3).
```
Doubling from $\lfloor AL\rfloor$ (enlarging $C_0$ to allow rounding) gives a summable tail tending to zero as $A\to\infty$ for each fixed $R$. This justifies taking $A\to\infty$ before $\epsilon\downarrow0$ in the real bracketing argument. The initial cutoff for $A=C_0(1+R)$ costs at most $C(1+R)\exp(CR^2 A)$ after scaling, by the same uniform-hit estimate. The denominator is eventually zero-free on each bounded disk. Normal family compactness and uniqueness from the real line now prove the asserted complex convergence and the bound $|D(q)|\le C\exp(C(1+|q|^3))$.

## Real rates and zeros

For $q>2$ put $b=q/2$. Start the process at $-x$, and remove the drift $q-2u$ up to $b$ while keeping the drift thereafter. Under this reference law $Y_u=-x+B_u$ for $u\le b$. The original likelihood is
```math
\exp\left(qx+2\int_0^b Y_u\,du-q^3/12\right)
```
by the [Gaussian change of law](CRITICAL-SURPLUS.md#the-cubic-rate-for-the-limiting-function). On survival the integral is nonpositive and the reference probability of surviving the first unit is $O(x)$ by reflection. For a lower bound require survival through time one in $[-M,0]$ with endpoint in $[-2,-1]$ for a large fixed $M$. This has probability at least $cx$ for small $x$: the killed density above at drift zero gives a positive multiple of $x$ before the lower restriction, and the chance of reaching $-M$ before zero is $x/M$. From this endpoint stay in $[-3,-1/2]$ up to $b$ with probability at least $c\exp(-Cb)$ by repeated unit-interval confinement and return to $[-2,-1]$. The future has a uniformly positive survival probability since the subsequent drift integrates to minus the square of elapsed time, as in the [critical-window strip argument](CRITICAL-SURPLUS.md#the-cubic-rate-for-the-limiting-function). On this restricted event the integral costs at most $O(1+b)$ in the exponent. Dividing by $x$ and taking $x\downarrow0$ yields
```math
\log D(q)=-q^3/12+O(1+q).
```
For the negative direction compare with constant drift $-q$ forever for a lower bound and drift $-q-2$ through time one alone for an upper bound. The former survival probability is $1-e^{-2qx}$ by the exponential martingale hitting formula. The latter has derivative at zero at most $2(q+2)+O(1)$ by the killed density. Thus $D(-q)\sim2q$.

It follows that $R^{-3}\log|D(Rx)|$ tends on the real line to $-(x_+)^3/12$. The complex growth bound and the [harmonic compactness argument](CRITICAL-SURPLUS.md#zeros) now give $\Theta(R^3)$ zeros in the radius-$R$ disk. Specifically Jensen's formula gives the upper bound, and a subsequence with $o(R^3)$ zeros would force the real limit to be real analytic near zero after removal of disk factors, contradicting the third derivative jump. This also gives order exactly three. Positivity on the real axis and Rouché's theorem on isolating disks give the root and distance claims.

## Matching the two critical windows

Let $F_\gamma$ be the [critical surplus function](CRITICAL-SURPLUS.md). The following convergence holds locally uniformly in complex $z$:
```math
\gamma^{-1/3} F_\gamma(\gamma^{1/3}z)\longrightarrow D(z/2)/2
\qquad(\gamma\downarrow0).
```
For real $z$, Brownian scaling in its formula turns the survival probability conditional on $G$ into $H_{z/2,\infty}(\gamma^{1/3}x)$ for $x=(-G-\gamma^{1/3}z/2)_+$. Thus the rescaled expectation tends to $D(z/2)\mathbb E[(-G)_+^2]=D(z/2)/2$ by dominated convergence, since $H_{z/2,\infty}(y)/y$ is bounded for positive $y$.

For complex convergence use a diagonal argument. Take any sequence $\gamma_j\downarrow0$. For each fixed $j$, use streets with $r=\lfloor\gamma_j^{2/5}n^{4/5}\rfloor$ and let $n$ grow. Then $\sqrt{r/L}\to\gamma_j^{1/3}$, so the critical surplus theorem in the present coordinates gives convergence of the scaled parking ratio to $e\gamma_j^{-1/3}F_{\gamma_j}(\gamma_j^{1/3}z)$. Pick one street for each $j$ with error at most $1/j$ on $|z|\le j$, $r/\sqrt n\ge j$ and $r/n^{4/5}\le2\gamma_j^{2/5}$. The present theorem applies along these streets, proving the matching limit on every compact set.

## Finite checks

Run `python3 verify_parabolic.py`. The [verifier](verify_parabolic.py) uses rational probabilities at $t=3/2$ to check both monotonicity bounds by direct enumeration, then recomputes each modified probability by the uniform-block average. The 163 cases vary the car count, street length, cutoff and replacement length. They test the discrete identities independently of the limiting argument.
