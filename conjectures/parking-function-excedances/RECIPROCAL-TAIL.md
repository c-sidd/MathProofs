# An exact tail law from a Gaussian limit for reciprocal-square phases

Let $\nu$ be the [limiting law of the scaled zero distances](ZERO-DISTANCE-LAW.md). For a zero $u+iy$ in the upper half-plane, the distance variable is $y^2|u|$ for the reciprocal Airy transform and $y^2|u|/32$ for the parabolic parking limit.

**Theorem (research draft).** The measure $\nu$ has a smooth density on the positive half-line and
```math
\nu((s,\infty))\sim\frac1{2s},\qquad
\int\min(s,a)\,d\nu(a)=\tfrac12\log s+\tfrac12(\log8+\gamma_E)+o(1).
```
Here $\gamma_E$ is Euler's constant. The positive moments of order $p$ are finite exactly for $p<1$. The tail statement takes the height limit defining $\nu$ first.

The input from the zero problem is [the half-plane identity (2)](ZERO-DISTANCE-LAW.md#mass-and-the-first-moment). The remaining argument concerns a random series. Let $v$ have Haar law on the closure of $(e^{it/m^2})_{m\text{ odd}}$ and set
```math
Z_N=N\sum_{m\ge1,\ m\text{ odd}} c_m v_m e^{-N^2/m^2},
\qquad c_m=(-i)^{(m-1)/2}m^{-3/2}.
```
For real $N\to\infty$ we prove convergence to a centered circular complex Gaussian $Z$ with $\mathbb E|Z|^2=1/8$, including convergence of the expected log modulus. The latter requires separate control near zero.

The [analytic extension of this Gaussian limit](BERGMAN-LIMIT.md) identifies a determinantal process for groups of zeros at a random height.

## Counting the relations that survive averaging

A product of phases and conjugates has mean zero unless the signed sum of the corresponding reciprocal squares vanishes, in which case its mean is one. This follows by averaging on the defining flow.

Fix $0<b<B<\infty$. For each fixed sign pattern of length $k\ge3$, the number of **minimal** relations
```math
\sum_{i=1}^k \epsilon_i/m_i^2=0,\qquad bN\le m_i\le BN,\quad\epsilon_i\in\{-1,1\}
```
is $O(N^{k/2-\delta_k})$ for some $\delta_k>0$. Minimal means no proper nonempty subsum vanishes.

For each prime $p$ the largest positive exponent among the $m_i$ must occur at least twice. Otherwise multiply by the squared least common multiple and reduce modulo $p$. At each positive level $j$ up to this maximum assign one factor $p$ to the subset $S=\{i:p^j\mid m_i\}$. Collect the factors as integers $d_S$ (empty products are one). Then
```math
m_i=\prod_{S\ni i}d_S,\qquad |S|\ge2,\qquad
\prod_S d_S^{|S|}\le(BN)^k.
```
Group each $d_S$ in a dyadic interval $[D_S,2D_S)$. There are only $O_k((1+\log N)^{2^k})$ boxes for fixed $B$, and $\prod D_S\le(BN)^{k/2}$. Some $D_S$ is at least a fixed multiple of $N^{1/2^k}$ since $m_1\ge bN$. If $|S|\ge3$, the product bound saves a further factor $D_S^{1/2}$ in the count of choices. If $|S|=2$, fix all the other factors. The relation has the form $U/d_S^2+V=0$ with $U,V$ fixed and nonzero by minimality. It allows at most one positive $d_S$, saving a factor $D_S$. Absorb the logarithms into the power saving. This proves the estimate without any independence assumption on the rational frequencies.

## The Gaussian limit

First restrict the series to $bN\le m\le BN$. Each coefficient has size $O_b(N^{-1/2})$. In any fixed mixed moment of orders $j,k$, partition each contributing relation into minimal vanishing blocks. Blocks of size two pair equal denominators of opposite signs. Relations admitting a partition with a larger block contribute $o(1)$ by the counting estimate, since the number of partitions is fixed. Pure pairings require $j=k$. In that case they contribute $j!$ times the $j$-th power of the variance up to $o(1)$: repetitions causing overcounting have at most $j-1$ free denominators. The variance tends by odd-index Riemann summation to
```math
\tfrac12\int_b^B x^{-3}e^{-2/x^2}\,dx.
```
These are the moments of a circular Gaussian, which determines its law by its moments. Orthogonality bounds the mean square of the omitted terms by the corresponding omitted variance, tending to zero as $b\downarrow0$ and $B\uparrow\infty$ after $N\to\infty$. The full integral including the half factor is $1/8$ by substitution. This proves the claimed weak convergence.

## Independent prime coordinates

A useful realization of the phases is
```math
v_m=\exp(2\pi i(U+K_m)/m^2).
```
Here $U$ is uniform on $[0,1)$, independent of a consistent system $K_m$ of uniform integer residues modulo $m^2$. To construct it, choose independent uniform base-$p$ digits for each odd prime $p$ and combine the required residues by the Chinese remainder theorem. For each finite set of indices this has the required distribution by averaging $t/(2\pi)$ over a full common period and separating its integer and fractional parts.

Condition on $U$ and all prime coordinates outside a chosen finite set. A term indexed by $m=pk$ with $p\nmid k$ and no other selected prime depends on the residue $K_p$ through the character of frequency $k^{-2}\bmod p^2$. This follows by solving for $K_m$ modulo $k^2p^2$ with its residue modulo $k^2$ fixed. For $1\le k<p/2$ these characters are nonconstant, distinct even up to sign, since two squares in this range cannot sum to $p^2$. Thus a real projection of a sum of these terms has conditional mean zero and variance half the sum of their squared moduli.

## Small values on polynomial scales

For all sufficiently large $N$ and all $u>0$ we claim
```math
\mathbb P(|Z_N|\le u)\le C(u+N^{-1/20}).
\tag{1}
```
Truncate at $m\le N^{11/10}$. The omitted variance is $O(N^{-1/5})$, so the probability of an omitted modulus larger than $N^{-1/20}$ is $O(N^{-1/10})$. Select all primes between $N^{4/5}$ and $N^{9/10}$. No retained index contains two selected primes or a selected square. The conditional real part of the truncation is therefore a constant plus independent centered blocks indexed by the selected primes. Within each block $k\le N^{3/10}<p/2$, so its variance is deterministic as above.

The aggregate conditional variance is bounded below by a positive constant. For each selected $p$ there are $\gg N/p$ odd multiples in $[N,2N]$, each contributing $\gg1/N$ to the variance. The sum of $1/p$ over the selected primes tends to $\log(9/8)$ by [Mertens' second theorem](https://mathworld.wolfram.com/MertensSecondTheorem.html). Each block has absolute value at most $C N p^{-3/2}\le C N^{-1/5}$ by absolute summation. The Berry–Esseen bound gives a conditional distribution function error $O(N^{-1/5})$ relative to the normal law of the same mean and variance, since the sum of third absolute moments is bounded by the maximum block bound times the aggregate variance. Normal interval probabilities are bounded by a constant times interval length, uniformly in the shift. Applying this to the real part and including the omitted terms proves (1).

## Very small values and smoothness

For a unit complex direction $\theta$ and real $t>0$ write
$\psi_N(t,\theta)=\mathbb E\exp(it\operatorname{Re}(\theta Z_N))$.
We prove for every $A>0$, uniformly for $N\ge1$ and $t\ge\sqrt N$ sufficiently large,
```math
|\psi_N(t,\theta)|\le C_A t^{-A}.
\tag{2}
```
Choose $P=(16tN)^{2/3}$ and select $l=\lceil C_A'\log t\rceil$ primes in $[P,2P]$, possible by the prime number theorem. In the real phase $t\operatorname{Re}(\theta Z_N)$, separate the constant, the single-prime blocks $Y_p$ and the terms whose indices contain at least two distinct selected primes. Here a single-prime block includes all powers of that prime if no other selected prime divides the index.

Uniformly under the conditioning above, $|Y_p|\le 2tNp^{-3/2}\le1/8$ by the sum over odd multiples. Its conditional variance is bounded below by an absolute positive constant. Indeed the terms $m=pk$ with $k<p/2$ have the orthogonality already proved and the term $m=p$ alone has amplitude $tNp^{-3/2}e^{-N^2/p^2}$ bounded below since $P\ge N$. All other terms of this block together have supremum norm $O(P^{-1/2})$ by the tail of $\sum k^{-3/2}$. Applying $1-\cos u\ge u^2/4$ to the difference of two independent copies yields $|\mathbb E e^{iY_p}|\le\rho<1$ conditionally, uniformly in all parameters.

For clarity, the mixed terms cannot simply be discarded at high frequencies. Denote the set of selected primes dividing $m$ by $S_m$. Each mixed term in the real phase has norm at most $b_m=tN m^{-3/2}$. Expand the exponential of their sum in its absolutely convergent power series. In each product, every selected prime outside the union of the participating $S_m$ still gives a factor bounded by $\rho$ by independence. Thus the conditional characteristic function is bounded by
```math
\rho^l\exp\left(\sum_{|S_m|\ge2}b_m\rho^{-|S_m|}\right).
```
Grouping by subsets and summing over their multiples bounds the exponent by
$C tN\sum_{j=2}^l\binom lj(\rho^{-1}P^{-3/2})^j=O(l^2/(tN))$.
Taking $C_A'$ large proves (2).

In particular every real projection has a density bounded by $C\sqrt N$ for large $N$ by Fourier inversion. Thus $\mathbb P(|Z_N|\le u)\le C\sqrt N u$. Together with (1) this makes the negative logarithms uniformly integrable as $N\to\infty$: integrate the tail at $u=e^{-v}$ from a fixed large threshold to $\log N$ using (1), then beyond $\log N$ using the density bound. The integrated tail is $O(e^{-v_0}+N^{-1/20}\log N+N^{-1/2})$ for threshold $v_0$ and $\log N\ge v_0$. Positive logarithms are uniformly integrable by bounded second moments.

For $N$ in any compact subinterval of $(0,\infty)$, (2) holds also after any fixed number of derivatives in $N$, with constants depending on the compact interval and derivative order. Indeed the block estimates hold there for large $t$ since $P\to\infty$. Differentiation before conditioning inserts finitely many products of sums of terms bounded by $C_j t m^{-3/2}$ per term, from derivatives of $N e^{-N^2/m^2}$. Each inserted index costs at most $\rho^{-|S_m|}$ in the independence bound. The weighted sum $\sum_m m^{-3/2}\rho^{-|S_m|}$ is bounded by $C(1+\rho^{-1}P^{-3/2})^l$, so the insertions cost only a fixed power of $t$ absorbed by increasing $C_A'$. Two-dimensional Fourier inversion therefore gives a smooth joint function of $N$ and the planar argument for the density of $Z_N$. The support is uniformly bounded on each compact parameter interval by absolute convergence. Since $\log|z|$ is locally integrable on the plane, $\mathbb E\log|Z_N|$ is smooth in $N>0$.

## Reading off the tail

Since $8|Z|^2$ is exponential of mean one, $\mathbb E\log|Z|=-(\log8+\gamma_E)/2$. Weak convergence and uniform integrability give convergence to this value. The half-plane identity now gives
```math
M(s)=\int\min(s,a)\,d\nu(a)
=\tfrac12\log s-\mathbb E\log|Z_{\sqrt s}|
=\tfrac12\log s+\tfrac12(\log8+\gamma_E)+o(1).
```
Also $M$ is smooth for $s>0$, so $\nu$ has density $-M''$ there. For fixed $b>1$, concavity gives
```math
\frac{M(bs)-M(s)}{b-1}\le s\nu((s,\infty))\le
\frac{M(s)-M(s/b)}{1-1/b}.
```
Let $s\to\infty$ and then $b\downarrow1$. Both limiting bounds approach $1/2$, proving the tail equivalent. The moment criterion follows by integration.

## Finite checks

Run [verify_reciprocal_tail.py](verify_reciprocal_tail.py) with standard Python. For odd denominators below 200, the script groups unordered sums of two reciprocal squares exactly. Four collisions between distinct pairs occur, including $1/35^2+1/5^2=2/7^2$. It checks the prime layers and the two-index recovery formula on each. For the sum of the 100 phases with unit coefficients the exact fourth moment is 19,920, compared with 19,900 from pairings alone. It also checks 568 character frequencies across the odd primes from 5 through 149. These are finite tests of the arithmetic steps. The limiting estimates rely on the arguments above.
