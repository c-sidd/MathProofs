# A uniform half-density dichotomy for parking excedances

Let $E_{m,n}(t)$ sum $t^{\#\{i:w_i>i\}}$ over successful parking words of $m$ cars on $n\ge m$ spaces. Count roots with multiplicity.

**Theorem (research draft).** There are absolute constants $\epsilon>0$ and $m_0$ such that for $m\ge m_0$:

- If $n\ge 2m-1$, every root is simple, real and negative.
- If $m\le n\le 2m-2$, at least $\epsilon m$ roots satisfy $|\operatorname{Im}t|\ge\epsilon$ and $|t|\le1/\epsilon$.

The first assertion holds at every size by the [determinant theorem](HALF-DENSITY.md). The second includes the ordinary square case, where [Jivin Meena's counterexample](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#counterexamplesParkingPeaks) first shows failure of real-rootedness at 17. The proof gives no numerical cutoff. It also shows that when $m/n\to1$, every fixed disk about $1$ contains linearly many nonreal roots. This last statement concerns fixed disks, even when a [shrinking disk is zero-free](INTERMEDIATE-SURPLUS.md).

Suppose the second assertion fails. Take a sequence with $m\to\infty$ and $n\le2m-2$ on which every compact subset of the complement of the real line contains $o(m)$ roots. Indeed take $\epsilon=1/j$ and $m\ge j$ in successive failures. Pass to a subsequence with $n/m\to A\in[1,2]$.

## A correction of low degree but large slope

First suppose $3/2\le A\le2$. Put $M=n-m+1$, $d=m-M\ge1$, $\delta=2-A$, so $d/m\to\delta\in[0,1/2]$. Write $y=1-1/t$ and
```math
P(y)=m^{-m}t^{-m}E_{m,n}(t),\quad
q_i=(n+1-iy)/m,\quad
T(y)=\prod_i q_i-\frac1m\sum_i\prod_{j\ne i}q_j,\quad C=P-T.
```
We claim
```math
C(0)=0,\quad \deg C\le d,\qquad
m^m C'(0)\ge\binom{m-1}{M}(M+1)^{M-1} M(m-1)^{d-2}.
```
The last two factors $M(m-1)^{d-2}$ together equal one when $d=1$.

Divide each row weight by $t$, giving weight $1-y$ at spots at or below the row index and one elsewhere. Only the last $m-1$ spots matter for success. Initially give each of these spots weight one, adjusting the total weight outside them to preserve each row sum $n-iy$. The [terminal summation](HALF-DENSITY.md#exact-summation-over-the-terminal-spaces) then gives $T$ after normalization. For each exceptional terminal cell (spot at or below the car index), decrease its weight by $y$ and add $y$ to the grouped outside weight. This recovers $P$.

Each change contributes $y/m^m$ times the weighted sum of assignments of the other cars that succeed with the moving car outside but fail with it at the cell. This follows by linearity since moving outside cannot hurt. In any such assignment a newly violated suffix of length $k$ contains the cell and exactly $k$ other cars. Necessarily $M\le k\le m-1$. Of the cars inside that suffix, at most $k-M$ can have a nonconstant weight, since only indices at least $n-k+1$ qualify and one of them is the mover. The $m-1-k$ remaining cars contribute degree at most one each. Including the factor $y$ gives degree at most $1+(k-M)+(m-1-k)=d$.

At zero every assignment has nonnegative weight. For the move of car $m$ at spot $m$, choose $M$ of the other cars to park in the last $M$ spots, giving $(M+1)^{M-1}$ words per set. Put the mover at spot one in the outside alternative and park the remaining $d-1$ cars in spots $2,\ldots,m-1$. The [ordinary circular count](HALF-DENSITY.md#exact-summation-over-the-terminal-spaces) gives $M(m-1)^{d-2}$ choices. These assignments succeed in disjoint blocks, but moving to spot $m$ overloads the last $M$ spots. This proves the slope bound. Stirling's formula, with $0\log0=0$, gives
```math
\liminf m^{-1}\log C'(0)\ge -\delta\log\delta.
```
Indeed the binomial entropy cancels the $(1-\delta)\log(1-\delta)$ from the terminal words, and the remaining powers of $m$ cost only $O(\log m)$ in the logarithm.

## What concentration near the real line would force

For $y$ near zero, the [fixed-density limit](FIXED-DENSITY.md) gives
```math
P(y)=\prod_{i=1}^m((n-iy)/m)\,R_m(y)
```
with $R_m$ converging locally uniformly to a nonvanishing analytic function on a fixed smaller disk, since $m/n\to1/A<1$ and $t=1$ is subcritical. In particular $m^{-1}\log P(0)\to\log A$.

Factor $P(y)/P(0)=\prod_{j=1}^m(1-u_j y)$. The $u_j$ are uniformly bounded by the zero-free disk. They are $t_j/(t_j-1)$ for the original roots $t_j$. Any weak limit of their empirical probability measures is supported on the real line. Indeed a compact set of nonreal $u$ maps back to a compact set of nonreal $t$. Comparing Taylor coefficients of the logarithms at zero gives, for every fixed integer $k\ge1$,
```math
\frac1m\sum_j u_j^k=\frac1m\sum_i(i/n)^k+O_k(1/m)\longrightarrow\int_0^1(x/A)^k\,dx.
```
The error follows by taking an analytic logarithm of $R_m(y)/R_m(0)$ on a smaller disk. Polynomial approximation on a bounded real interval therefore identifies the unique limit as uniform on $[0,1/A]$.

On $I=[A,2A]$ it follows that
```math
\limsup m^{-1}\log\|P\|_I\le\max_{y\in I}\int_0^1\log|A-xy|\,dx=\log A-1,
```
where the norm is the supremum. Indeed pass to convergent maximizers along a subsequence, truncate $\log|1-uy|$ below at $-B$ before taking the limit, then send $B$ to infinity. The integral equals $\log A-1+(y-A)y^{-1}\log((y-A)/A)$ with the endpoint interpreted by continuity. The same upper bound holds for $T$ by applying the truncated logarithm to its product and each product omitting one factor. For fixed $B$ the omitted term costs only $O_B(1)$ in the logarithm, uniformly in its index. Thus the bound holds for $C$ as well.

## Extrapolation contradicts the slope

Map $I$ onto $[-1,1]$ by $x=2y/A-3$. The Chebyshev expansion of $C$ in $x$ has coefficients bounded by $2\|C\|_I$ by cosine orthogonality. At $x=-3$ the degree-$k$ Chebyshev polynomial has derivative of magnitude $k\sinh(kL)/\sqrt8$, where $L=\log(3+\sqrt8)$, by the hyperbolic cosine formula. Consequently $|C'(0)|\le O(d^2)e^{dL}\|C\|_I$. Combining the estimates forces
```math
0\le \log(2-\delta)-1+\delta L+\delta\log\delta.
```
But the right side is convex on $[0,1/2]$ since $1/\delta-1/(2-\delta)^2>0$ in the interior. Its endpoint values are $\log2-1<0$ and $\log(3/2)-1+\tfrac12\log((3+\sqrt8)/2)<-0.05$. This excludes the first range, including $d=o(m)$.

## Higher densities and the square endpoint

For $1<A<3/2$, occupancy tends to $1/A>2/3>1-e^{-1}$. The [positive-real accumulation theorem](FIXED-DENSITY.md#a-positive-real-accumulation-point) puts linearly many roots in every fixed disk about a positive real $t_c$.

For $A=1$ we show the same with $t_c=1$. Let $R=E_{m,n}/\prod_i(i+(n-i)t)$. At real $0<t\le1$, each preference is stochastically smaller than or equal to a uniform preference, because the row weights are nonincreasing. Success is decreasing in the preferences, so
```math
1\ge R(t)\ge (n-m+1)(n+1)^{m-1}/n^m\ge1/n.
```
At any fixed $t>1$, the expected number of preferences per spot in the last $k=\lfloor\eta n\rfloor$ spots is at least $\sum_{i\le\min(m,n-k)}t/(i+(n-i)t)$. Its limit as $n\to\infty$ and then $\eta\downarrow0$ is
```math
\int_0^1\frac{t\,dx}{x+(1-x)t}=\frac{t\log t}{t-1}>1.
```
Choose a small fixed $\eta>0$ giving a strict gap. Independence and the exponential Markov bound for the lower tail of the suffix count give $R(t)\le e^{-c_t n}$, because success requires at most $k$ such preferences.

For clarity, if only $o(n)$ zeros occurred in some fixed disk about one along a subsequence, take a smaller concentric disk in the right half-plane avoiding boundary zeros. Divide $R$ by the disk Blaschke product of its interior zeros. The logarithm of the modulus of this quotient divided by $n$ is harmonic and bounded above uniformly, by the boundary estimate $|R(t)|\le\prod_i(i+(n-i)|t|)/|i+(n-i)t|\le C^m$. At one it is bounded below by $-\log(n)/n$. Harnack compactness gives a subsequential harmonic limit. On compact real subintervals of the diameter the removed logarithms divided by $n$ tend to zero in $L^1$, since each disk factor has uniformly bounded absolute log integral there [as in the fixed-density proof](FIXED-DENSITY.md#a-positive-real-accumulation-point). Thus the limit vanishes on the diameter below one and by real analyticity above one as well. This contradicts the strict exponential bound above one by taking an almost-everywhere converging subsequence. This proves the asserted linear count.

Finally these positive-centered disks cannot concentrate their linear count arbitrarily close to the real line. For a degree-$p$ polynomial with nonnegative coefficients and positive constant term, the sector $|\arg t|<\alpha$ contains at most $2p\alpha/\pi+1$ zeros for generic $0<\alpha<\pi/2$. Indeed along the upper ray the imaginary part has coefficients proportional to $\sin(k\alpha)$ times the original coefficients. Descartes' rule gives at most $\lfloor p\alpha/\pi\rfloor$ positive zeros. Hence the continuous argument starting at zero decreases in net by at most $(\lfloor p\alpha/\pi\rfloor+1)\pi$, since it must cross each intervening multiple of $\pi$. The argument principle on the sector gives the bound by adding the large arc change $2p\alpha+o(1)$ and using conjugation on the two rays. Choose the angle avoiding all root arguments and rational multiples of $\pi$.

Take a closed disk of radius less than half its positive center, containing at least $c m$ roots for large $m$. Choose $\alpha$ so small that $2\alpha/\pi<c/2$. Since $p\le m$, the part of the disk outside the open sector is a compact subset off the real line containing a positive fraction of the roots. This contradicts the assumed sequence and finishes the proof.

## Finite checks

Run `python3 verify_density_boundary.py` in this directory. The [integer verifier](verify_density_boundary.py) assigns subsets of cars to spots from right to left and discards overloaded suffixes. For $3\le m\le9$ and $m+1\le n\le2m-1$ it interpolates the exact polynomials, checks the degree and slope bounds and counts nonreal roots by Sturm chains. These checks test the identities at small sizes. The uniform asymptotic conclusion uses the argument above.
