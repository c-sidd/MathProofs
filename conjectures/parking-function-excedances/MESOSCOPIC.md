# Root counts on every intermediate scale and asymmetric tails

Let $m=n-r$ cars park in $n$ spaces, and let $X$ count the strict preference excedances of a uniform successful word. Set $Y=X-m/2$. Suppose
```math
h=h_n\to0,\qquad nh^2\to\infty,\qquad r=o(nh),\qquad h>0.
```
**Theorem (research draft).** The number of roots of $E_{m,n}$ in $|\log t|\le h$, with multiplicity and the principal logarithm, is $\Theta(nh^2)$. All are nonreal for large $n$. Moreover for each fixed $a>0$,
```math
\frac{\log\mathbb P(Y\ge a n h)}{nh^2}\to-6a^2,
\qquad
\frac{\log\mathbb P(Y\le-a n h)}{nh^2}\to-3a^2.
```
In particular the square case has order $n^{1-2\alpha}$ nonreal roots in $|\log t|\le n^{-\alpha}$ for every $0<\alpha<1/2$. The [logarithmic window result](ZERO-DENSITY.md) gives a sharper equivalent on its specific scale. The present result does not identify the leading constant in general.

## A tilted circle

Write $N=n+1$, $D=N-m=r+1$ and fix a real $s=zh$ with $z$ fixed. On the circle of $N$ spots take independent preferences $w_i$ with probabilities
```math
p_{ij}=e^{s((i-j)\bmod N)/N}/Z,\qquad Z=\sum_{k=0}^{N-1}e^{sk/N}.
```
Use residues from zero to $N-1$. For a word cut after $k$, relabel the spots $k+1,\ldots,k+N$ as $1,\ldots,N$ cyclically. Let $V_k$ be the resulting sum of car indices minus preferences, divided by $N$. Before cutting, the exponent summed over cars equals $s(X+V_0)$. Let $G_k$ be the event that the word after cutting parks in spots $1,\ldots,n$. Each word has exactly $D$ valid cuts among $1,\ldots,N$ by the [circular construction](EXTRA-SPACES.md#the-parking-deficiency). The uniform success probability is $D/N$, so
```math
\mathbb E_{\rm park}e^{sY}
=\left(e^{-s/2}Z/N\right)^m\frac ND\,
\mathbb E_p[\mathbf1_{G_0}e^{-sV_0}].
```

Cutting the product law translates its set of row indices by $-k$ modulo $N$. We may reorder rows in the expectation since success and the sum of preferences are invariant under reordering. At most $D$ rows need replacement to recover the original set, as each set misses only $D$ indices. Each replacement changes a word probability by a factor between $e^{-|s|}$ and $e^{|s|}$. Consequently the last expectation multiplied by $N/D$ lies within factors $e^{\pm D|s|}$ of
```math
\mathbb E_p\left[\frac1D\sum_{k:G_k} e^{-sV_k}\right].
```
This comparison avoids a factor of $N$ even when $nh^2$ grows arbitrarily slowly.

Let $C_k$ count preferences in spots $1,\ldots,k$. Then $V_k=V_0-(C_k-k)-Dk/N$. For a valid cut $C_k-k$ is within $D$ of the minimum over all cuts, by the first-visit description in the circular construction. Thus $0\le V_{\max}-V_k\le2D$ for valid cuts, with $V_{\max}=\max_k V_k$. We obtain
```math
\log\mathbb E_{\rm park}e^{sY}
=m\log(e^{-s/2}Z/N)+\log\mathbb E_p e^{-sV_{\max}}+O(D|s|).
```
The error is $o(nh^2)$. By Taylor expansion for a uniform grid variable the first term is $m(-s/(2N)+(1-N^{-2})s^2/24+O(|s|^3))$.

## Estimating the maximum

For each cut $k$, $V_k$ is a sum of independent variables of range at most one. Its mean is $O(D)$ uniformly, since the full $N$-row array is doubly stochastic and deleting $D$ rows changes the sum by at most $D$. Its variance is $m(1/12+O(|s|+N^{-2}))$, as each row differs from grid-uniform by a relative $O(|s|)$. Hence uniformly in $k$, for fixed real $v$,
```math
\log\mathbb E_p e^{vhV_k}=nh^2(v^2/24+o(1)).
```

We give a maximal estimate to avoid paying for all $N$ cuts. In a block of $L$ consecutive spots let $W$ be the maximum absolute centered count of its initial segments (centering by the actual expectation). For $0\le u\le1$,
```math
\mathbb E_p e^{uW}\le C\exp(CLu^2).
```
Indeed replace the means by counts from an independent copy using Jensen's inequality. The resulting differences have unchanged joint law when each pair is independently swapped by a fair sign. By the triangle inequality and Cauchy–Schwarz it suffices to bound the exponential moment at $2u$ for the maximum absolute signed count of one sample. Given the preferences, order the $J$ hits in the block by spot, resolving ties arbitrarily. The maximum is bounded by the maximum absolute partial sum of $J$ independent signs. The exponential martingale bound gives tail at most $2\exp(-x^2/(2J))$ for $J>0$, hence moment at most $C\exp(CJu^2)$ by integration. Finally $J$ is a sum of independent indicators with mean at most $L$ by double stochasticity of the full array. Its generating function gives the claimed estimate.

Applied to the whole circle this gives $\mathbb E_p V_{\max}=O(D+\sqrt n)$ by the formula for $V_k$ and the uniform mean bound. Also $V_{\max}\ge-D$ since averaging over cuts gives $-mD/(2N)$. For $s\ge0$ Jensen's inequality and this deterministic bound squeeze $\log\mathbb E_p e^{-sV_{\max}}$ to $o(nh^2)$.

For $s<0$ the single-cut estimate gives a lower rate $z^2/24$. For the upper bound partition the circle into $B$ consecutive blocks of length at most $\lceil N/B\rceil$, with $B$ fixed. In each block the maximum of $V_k$ is bounded by its initial value plus $W+O(D)$ by subtracting the centered prefix counts. Apply Hölder with exponents $p_0>1$ and $q_0=p_0/(p_0-1)$ to the exponential of this bound, then sum over blocks. After division of the logarithm by $nh^2$ the upper limit is at most
```math
p_0 z^2/24+C q_0 z^2/B.
```
Send $B$ to infinity and then $p_0$ down to one. Combining the two contributions proves
```math
\frac1{nh^2}\log\mathbb E_{\rm park}e^{zhY}\to
f(z)=\begin{cases}z^2/12&z<0,\\z^2/24&z\ge0.\end{cases}
```

## The two tails

Put $U=Y/(nh)$ and $v_n=nh^2$. Exponential Markov bounds optimized over $z$ give the claimed upper rates. For the lower bounds tilt by $e^{v_n z U}$ divided by its mean. Under this law $U$ concentrates at $f'(z)$, since Markov bounds at $z\pm\delta$ have strictly negative exponential rates outside any fixed neighborhood of $f'(z)$ for sufficiently small fixed $\delta>0$. Choose $f'(z)$ just inside the desired tail and restrict to a small interval around it contained in that tail. Undoing the tilt gives lower rate at least $f(z)-zf'(z)-|z|\epsilon$ for radius $\epsilon$. Let the radius decrease to zero and the center approach the threshold. This gives the rates stated above.

## Counting zeros by the change of curvature

Let $H_n(z)=\mathbb E_{\rm park} e^{zhY}$ for complex $z$. It is entire, $H_n(0)=1$, and $|H_n(z)|\le H_n(\operatorname{Re}z)$. By convexity of the real log transform and its endpoint estimates, $u_n=v_n^{-1}\log|H_n|$ is uniformly bounded above on each fixed disk. Jensen's formula on a disk of radius two bounds the number of zeros in the closed unit disk by $O(v_n)$.

If some subsequence had $o(v_n)$ zeros there, choose a radius $R\in(1/2,1)$ avoiding all their moduli. Remove the interior zeros by dividing $H_n$ by the product of disk factors $(z/R-\alpha)/(1-\bar\alpha z/R)$ for zeros $R\alpha$, repeated with multiplicity. The normalized log modulus of the quotient is harmonic, bounded above by the boundary bound, and nonnegative at zero. Harnack compactness gives a subsequence converging locally uniformly to a harmonic function. On $[-R/2,R/2]$ the difference from $u_n$ tends to zero in $L^1$: each factor contributes a uniformly bounded integral of its absolute log modulus before normalization, by comparison with $\log(2/|x/R-\operatorname{Re}\alpha|)$. Hence the harmonic limit agrees there with $f$, by almost-everywhere subsequential convergence and continuity. This is impossible because a harmonic restriction is real analytic and $f$ has different one-sided second derivatives at zero.

Thus the unit disk contains $\Theta(v_n)$ zeros. The exponential map $t=e^{hz}$ is injective there for large $n$, and maps the real diameter to positive numbers where the polynomial has no roots. This proves the root count.

**Consequence for the nearest root.** For $r=o(n)$ the nearest-root distance in the log coordinate is $O(n^{-1/2}+r/n)$. Otherwise, along a subsequence its ratio to $b_n=n^{-1/2}+r/n$ tends to infinity. Choose $h$ as the geometric mean of $b_n$ and the smaller of that distance and one. This satisfies all three hypotheses and leaves the disk empty, a contradiction. For $r/\sqrt n\to\infty$ this upper bound complements the [zero-free lower bound](INTERMEDIATE-SURPLUS.md).

## Finite checks

Run `python3 verify_mesoscopic.py` in this directory. The script enumerates short circular words to check the displacement and valid-cut identities. It also reports finite tail rates at $h=n^{-1/4}$ and $a=0.3$ using exact square coefficient rows. The logs for this diagnostic are floating point. The finite rates need not be close to their limits.
