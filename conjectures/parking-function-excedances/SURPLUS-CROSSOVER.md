# A transition at twice the empty-space fraction

Let $m=n-r$ cars park on $n$ spaces. Write $X$ for the number of strict preference excedances of a uniform parking word, $N=n+1$, $D=N-m$ and $c_n=m-m(m+1)/(2N)$. Take $h>0$ with
```math
h\to0,\qquad v=nh^2\to\infty,\qquad r/(nh)\to a\in(0,\infty).
```
**Theorem (research draft).** For real $z$,
```math
\frac1v\log\mathbb E_{\rm park} e^{zh(X-c_n)}\longrightarrow
F_a(z)=\begin{cases}
z^2/12 & z\le 2a,\\
z^2/12-z^2\left((1-b)^3/6-(1-b)^4/8\right)& z>2a,\quad b=\sqrt{2a/z}.
\end{cases}
```
Every fixed disk of positive radius centered at $2a$ in the coordinate $\log(t)/h$ contains $\Theta(v)$ nonreal roots of $E_{m,n}(t)$ with multiplicity. We use the principal logarithm.

In particular if $\sqrt n\ll r\ll n$ (both ratios tend to zero), take $h=r/n$. Every fixed relative neighborhood $|\log t-2r/n|\le\epsilon r/n$ contains order $r^2/n$ nonreal roots. Hence
```math
\limsup\frac{n}{r}\min_{E_{m,n}(t)=0}|\log t|\le2.
```
This is an upper bound for the nearest root. It does not rule out closer roots. For $r=o(nh)$ the [intermediate-scale theorem](MESOSCOPIC.md) gives the limiting formula with $a=0$.

## Independent preferences on a circle

Give car $i$ probability $P_i(j)$ proportional to $\exp(hz\mathbf1_{j>i})$ at $1\le j\le N$. Let $G$ mean success on the first $n$ spaces, so in particular no car chooses $N$. For uniform preferences on the circle the probability of $G$ is $D/N$ by the [valid-cut count](EXTRA-SPACES.md#the-parking-deficiency). Thus
```math
\log\mathbb E_{\rm park} e^{zh(X-c_n)}
=\sum_{i=1}^m\log(1+(1-i/N)(e^{hz}-1))-zh c_n
+\log\frac{P(G)}{D/N}.
```
The first two terms together are $v(z^2/12+o(1))$ by Taylor expansion and $\int_0^1 x(1-x)\,dx=1/6$.

For a bounded Lipschitz function $u$ on $[0,1]$, write $Q_i(j)=P_i(j)e^{h u(j/N)}/Z_i$, where $Z_i$ normalizes the row. Denote Lebesgue averages by bars and put
```math
L(y)=-a+z(y-1/2),\qquad L_u(y)=L(y)+u(y)-\bar u.
```
Uniformly in the column $j$,
```math
\sum_i Q_i(j)=1+h L_u(j/N)+o(h).
```
Indeed expand each row relative to $1/N$ to first order, subtracting its row mean. The average of $\mathbf1_{j>i}$ divided in sum by $N$ is $\min(j-1,m)/N=j/N+O(D/N)$, the average row mean of the indicator tends to $1/2$, and $m/N=1-ah+o(h)$. The expansion with $u=0$ applies to $P$.

## A matching upper bound for success

When $z\le2a$ choose $u=0$. Otherwise set $u(y)=-z(y-b)_+$ with $b$ as above. Then $u$ is nonpositive and nonincreasing. In the latter case $L_u(y)=z(y-b)$ for $y<b$ and zero thereafter, since $zb^2/2=a$. In both cases $\int L_u u=0$.

For a successful word the number of preferences in every suffix of the circle in linear order is at most its length. Summation by parts therefore gives $\sum_i u(w_i/N)\ge\sum_{j=1}^N u(j/N)$. Changing measure yields
```math
P(G)\le Q(G)\exp\left(\sum_i\log Z_i-h\sum_j u(j/N)\right).
```
Expand the exponent to second order. The linear term divided by $v$ tends to $\int L u$ by the column expansion for $P$. The quadratic term divided by $v$ tends to $\operatorname{Var}(u)/2$, where variance is under the uniform law on $[0,1]$, since every row is uniformly within relative $O(h)$ of uniform. The remainder is $O(nh^3)$. Thus the limiting exponent divided by $v$ is $-\operatorname{Var}(u)/2$.

It matters that $Q(G)=O(h)$, since $v$ can grow more slowly than $|\log h|$. Each row is a mixture with weight $1-Ch$ on the uniform distribution for fixed sufficiently large $C$. Retain only cars drawn from this component. Success implies success for those cars. Given their number $J$, their success probability is $(N-J)/N$, so $Q(G)\le1-m(1-Ch)/N=O(h)$. As $D/N\sim ah$, this proves
```math
\limsup v^{-1}\log(P(G)/(D/N))\le-\operatorname{Var}(u)/2.
```

## Enough valid cuts near the original endpoint

Fix $0<\epsilon<1$. Use a product law $R$ in which row $i$ has probabilities proportional to
$\exp(h(1-\epsilon)(z\mathbf1_{j>i}+u(j/N)))$.
Its first-order load profile is $(1-\epsilon)L_u-\epsilon a$. For $z>2a$ this is everywhere at most $-\epsilon a$. For $z\le2a$ the average of $L$ on $[x,1]$ is $-a+zx/2\le0$. Thus in either case the expected number of preferences in any suffix of length $l$ is at most $(1-\epsilon ah/2)l$ for large $n$, by the uniform column estimate and the uniform Riemann sum error for Lipschitz profiles.

Write $S_j=\#\{i:w_i\le j\}-j$, so $S_N=-D$. The maximum centered prefix fluctuation is $O_{\mathbb P}(\sqrt n)$ under $R$. To see this, symmetrize using an independent copy and independent fair signs on the paired differences. The expected maximum is bounded by twice the expected maximum absolute partial sum of $m$ signs by ordering one sample by preference, hence is $O(\sqrt n)$ by the martingale maximal inequality. The same estimate holds for prefix counts of any independent row variables, including those with different laws.

Fix $0<\delta<1/2$. Since $\sqrt n=o(nh)$, with probability tending to one all $j\le(1-\delta)N$ satisfy
$S_j\ge-D+\epsilon a\delta nh/3$.
By the circular construction the valid cuts are first visits to the $D$ levels beginning at $\min S\le-D$. Consequently at least $\lfloor\epsilon a\delta nh/4\rfloor$ of the cuts after $(1-\delta)N$ are valid with probability tending to one.

## Cost of rotating a word

For $k$ in that last block let $T_k$ subtract $k$ cyclically from each preference. It adds $l=N-k$ modulo $N$. We claim uniformly there, with probability tending to one under $R$,
```math
\log\frac{P(T_k w)}{R(w)}
\ge-v\left(\tfrac12\operatorname{Var}(u)+C(\epsilon+\delta)+o(1)\right).
```
Here $C$ is independent of the two small parameters. First consider expectations. For bounded row scores $A,B$ the divergence from the law proportional to $e^{hA}$ to that proportional to $e^{hB}$ is $h^2\operatorname{Var}_{\rm unif}(A-B)/2+O(h^3)$ by Taylor expansion of the two log normalizers and the expectation of $h(A-B)$. Take $A=(1-\epsilon)(z\mathbf1_{j>i}+u(j/N))$ and $B=z\mathbf1_{T_k j>i}$. The negative divergence is the expected log ratio in each row. The two indicators disagree on at most $2l$ of the $N$ positions, so boundedness gives variance $\operatorname{Var}(u)+O(\epsilon+\delta+1/N)$ uniformly.

For the fluctuation, the sum of the unrotated scores has standard deviation $O(\sqrt n)$. As $l$ varies, the change in each exceedance indicator is
```math
\mathbf1_{(i-w_i)\bmod N<l}-\mathbf1_{N-w_i<l}.
```
These count crossing the car index and wrapping past $N$, respectively. The prefix estimate above applied to the two sets of row variables bounds the maximum centered fluctuation by $O_{\mathbb P}(\sqrt n)$. Multiplication by $h$ gives $o_{\mathbb P}(v)$, proving the claim with a deterministic error tending to zero on events of probability tending to one.

Each $T_k$ is a bijection, hence
```math
P(G)=\frac1N\mathbb E_R\sum_{k=1}^N\mathbf1_{G}(T_k w)\frac{P(T_k w)}{R(w)}.
```
Keep just the late valid cuts on the intersection of the two high-probability events. Their number divided by $N$ is at least a fixed positive multiple of $D/N$ for fixed $\epsilon,\delta$. Taking logs, dividing by $v$, and sending $\epsilon,\delta$ to zero proves the matching lower bound. Finally $\operatorname{Var}(u)/2=z^2((1-b)^3/6-(1-b)^4/8)$ when $z>2a$. This completes the real transform limit.

## Zeros near the change in the third derivative

For $z>2a$ one may write
```math
F_a(z)=z^2/24+az/2-(2a)^{3/2}\sqrt z/3+a^2/2.
```
Thus $F_a$ is twice continuously differentiable, but its third derivative jumps from zero to $-1/(16a)$ at $2a$. In particular it is not real analytic across this point.

Let $H_n(z)=\mathbb E_{\rm park}e^{zh(X-c_n)}$. The functions $v^{-1}\log H_n$ on the real line are convex and converge locally uniformly by their pointwise convergence to the finite continuous limit. Indeed bounds at neighboring points give uniform bounds on secant slopes on each compact interval. Since $|H_n(z)|\le H_n(\operatorname{Re}z)$, the normalized log moduli are locally bounded above on the plane. Jensen's formula centered at $2a$ now bounds the count in each fixed disk by $O(v)$. If some disk had $o(v)$ zeros along a subsequence, the [Blaschke factor argument](MESOSCOPIC.md#counting-zeros-by-the-change-of-curvature) centered at $2a$ would give a harmonic function agreeing with $F_a$ on an interval across $2a$. The lower bound at the center for harmonic compactness follows from the real transform limit there. The third derivative jump excludes this possibility. On any bounded disk the exponential map $t=e^{hz}$ is eventually injective, and the real diameter contributes no zeros since $H_n$ is positive on the real axis.

In fact for each such disk there exists $\eta>0$ such that order $v$ of its roots have $|\operatorname{Im}z|\ge\eta$. For each real center $x$ in the projected interval apply Jensen's formula to $H_n(z)e^{-vF_a'(x)(z-x)}$ on radius $2\eta$. Taylor's bound and real uniform convergence bound its normalized log modulus there by $F_a(x)+O(\eta^2)+o(1)$ uniformly in $x$. Subtracting the center value gives at most $v(O(\eta^2)+o(1))$ zeros on radius $\eta$. Cover the strip $|\operatorname{Im}z|\le\eta/2$ in the disk by $O(1/\eta)$ such disks. For sufficiently small fixed $\eta$ and then sufficiently large $n$ this accounts for less than half the lower bound. Renaming $\eta/2$ proves the assertion.

## A tail threshold at one third of the surplus

Take $h=r/n$ and $a=1$ as in the nearest-root bound. For fixed $x>0$,
```math
\frac{n}{r^2}\log\mathbb P_{\rm park}(X-c_n\ge xr)\to-I(x),\qquad
\frac{n}{r^2}\log\mathbb P_{\rm park}(X-c_n\le-xr)\to-3x^2.
```
Here $I(x)=3x^2$ up to $x=1/3$. For $x>1/3$ take the unique $z>2$ solving
$x=z/12+1/2-2^{3/2}/(6\sqrt z)$ and set $I(x)=xz-F_1(z)>3x^2$.
Indeed $F_1'$ increases strictly from minus infinity to infinity and $F_1'(2)=1/3$. The [exponential tilt proof](MESOSCOPIC.md#the-two-tails) therefore gives the Legendre transform at both thresholds. The strict inequality follows by testing $z=6x>2$, where $F_1(z)<z^2/12$.

## Finite checks

Run `python3 verify_crossover.py`. The [exact verifier](verify_crossover.py) enumerates all $1\le m\le n\le4$ with rational row weights, checks the indicator changes under rotation and the first-visit and late-cut counts against direct parking, checks the likelihood inequality and uniform thinning bound, and recovers the same total success mass at every rotation. The asymptotic estimates are mathematical arguments above.
