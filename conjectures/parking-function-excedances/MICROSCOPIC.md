# An odd-frequency expansion at the zero spacing scale

Let $A$ be the [reciprocal Airy transform](CHERNOFF-ZEROS.md#the-reciprocal-airy-integral). The [local count](CHERNOFF-LOCAL.md) gives order $T^2$ zeros per unit height near $T$. Here we resolve the scale $T^{-2}$.

**Theorem (research draft).** As $T\to+\infty$, locally uniformly in complex $w$,
```math
\frac{A(iT+w/T^2)}{2iT}=S_T(w)+o(1),\qquad
S_T(w)=\sum_{k=0}^\infty\frac{(-i)^k}{(2k+1)^{3/2}}
\exp\left(\frac{w+iT^3/3}{(2k+1)^2}\right).
\tag{1}
```
The phases depend on $T$. Two consequences are uniform in those phases.

* Every zero $x$ of $A$ of sufficiently large absolute height $T=|\operatorname{Im}x|$ has $\operatorname{Re}x<-1/(5T^2)$.
* There exists an absolute $C$ such that every disk $|x-iT|<C/T^2$ at sufficiently large $T$ contains a zero. In particular the gap to the next higher zero is $O(T^{-2})$.

For the [parking limit](PARABOLIC-WINDOW.md) $P(z)$, the relation $z=-2^{5/3}x$ implies that every sufficiently high zero is on the **right**, with $\operatorname{Re}z>32/(5|\operatorname{Im}z|^2)$. The disk conclusion transfers by scaling and conjugation. Thus there are zeros at horizontal distance of order the inverse square of the height near every high level, even though [some zeros recur much farther away](CHERNOFF-BAND.md). For the entire Chernoff density the two reflected families are eventually disjoint, with no high zeros on the imaginary axis. All these statements concern the limiting functions.

The [distance distribution theorem](ZERO-DISTANCE-LAW.md) uses this expansion to show that inverse-square scaled horizontal distances have a limiting probability law with infinite mean.

## From Airy residues to oscillatory integrals

Begin on the line $w=-1+iv$ with $|v|\le(\log T)^3$. Put $x=iT+w/T^2$. With $-a_j$ the Airy zeros in order of increasing modulus and $b_j=(3\pi(j-1/4)/2)^{2/3}$, the [Airy zero and derivative expansions](https://dlmf.nist.gov/9.9) give
```math
a_j=b_j+O(j^{-4/3}),\qquad
1/\operatorname{Ai}'(-a_j)=(-1)^{j-1}\sqrt\pi\, b_j^{-1/4}(1+O(j^{-1})).
```
The derivative error here is deliberately loose. In the [residue series](CHERNOFF-ZEROS.md#the-residue-side) its total cost is $O(1)$. Replacing $a_j$ in the exponent costs at most
$C\sum_j j^{-1/6}\min(1,Tj^{-4/3})=O(T^{5/8})$
by splitting at $T^{3/4}$ and using $\operatorname{Re}x<0$.

Take a smooth cutoff $\chi(b)$ zero for $b\le1/2$ and one for $b\ge1$. Insert it at $b=\sqrt{b_j}$, which leaves all terms unchanged. Apply Poisson summation in the real index $s=1/4+2b^3/(3\pi)$ with weight $-e^{i\pi s}$, extending by zero below the cutoff. For each $T$ this is a Schwartz function because of the negative real tilt. The resulting sum, before division by $2iT$, is
```math
-\frac2{\sqrt\pi}\sum_{m\text{ odd in }\mathbb Z}e^{-i\pi m/4} I_m,
\qquad
I_m=\int_0^\infty \chi(b)b^{3/2} e^{wb^2/T^2}
 e^{i(Tb^2-2mb^3/3)}\,db .
\tag{2}
```
Indeed the Fourier frequencies after including the alternating sign are $m/2$ for odd $m$, and $ds=2b^2db/\pi$.

## Uniform summation of the saddles

Here are bounds to justify summing a growing set of stationary points. Use a smooth dyadic partition on $b\asymp B$, $B\ge1/4$, and for estimates alone absorb the imaginary part of $w$ into $T'=T+v/T^2$. After scaling $b=Bu$ the phase is $T'B^2u^2-2mB^3u^3/3$. After removing $B^{5/2}$ the amplitudes have bounded derivatives of every fixed order, since $(B/T)^j e^{-cB^2/T^2}$ is bounded.

Unless $m>0$ and $mB$ is within a fixed factor of $T'$, the phase derivative on the support has magnitude at least a constant times $T B^2+|m|B^3$. Two integrations by parts bound the piece by
```math
C B^{5/2}(TB^2+|m|B^3)^{-2}.
```
The sum over these $m$ is $O(T^{-1}B^{-5/2})$ by comparison with the integral in $|m|$ from zero to infinity. Summing dyadically costs $O(1/T)$. In the comparable case there is one possible saddle $u=T'/(mB)$ with nonzero second derivative of order $TB^2$. Splitting into a fixed small neighborhood of this point and its complement, the second derivative estimate near it and one integration by parts elsewhere bound the piece by $CB^{5/2}/\sqrt{TB^2}$. Equivalently one can cut out a radius $(TB^2)^{-1/2}$ about the saddle and integrate by parts on both sides using linear growth of the phase derivative there. Each $m$ has a bounded number of comparable blocks, giving a total bound $CTm^{-3/2}$ per positive $m$ from them.

For each fixed positive odd $m$, put $b=Tu$ near the saddle. The phase divided by $T^3$ is $u^2-2mu^3/3$, with value $1/(3m^2)$ and second derivative $-2$ at $u=1/m$. One-dimensional stationary phase gives
```math
I_m=\sqrt\pi\,T m^{-3/2}e^{w/m^2+iT^3/(3m^2)-i\pi/4}+o(T).
```
The error is uniform in the indicated $v$ range: on a fixed cutoff about $1/m$ the finitely many amplitude derivatives in the stationary phase remainder grow at most as powers of $\log T$, while the large parameter is $T^3$. Outside that cutoff the comparable blocks are nonstationary and the previous integration by parts applies. The summable bound above permits truncation at any fixed frequency followed by removal of that truncation after passing to the limit. Combining with (2) gives (1) on this line, since $-e^{-i\pi(m+1)/4}=i(-i)^k$ for $m=2k+1$. The same proof works on every fixed line $\operatorname{Re}w=-b_0<0$.

## Continuing across the axis

Fix $b_0\ge1$ and take a rectangle
$-b_0\le\operatorname{Re}w\le B\log T$, $|\operatorname{Im}w|\le(\log T)^3$,
with $B$ larger than twice the constant in [the moving saddle estimate](CHERNOFF-LOCAL.md#moving-the-saddle-contour-toward-the-axis). Consider the analytic difference
```math
E_T(w)=e^{-w-iT^3/3}\left(A(iT+w/T^2)/(2iT)-S_T(w)\right).
```
On the left edge it is $o(1)$ uniformly by the calculation above. On the right edge $e^{-w-iT^3/3}S_T(w)=1+o(1)$ by absolute summability. The normalized $A$ term also tends uniformly to one by the moving saddle estimate and $-x^3/3=iT^3/3+w+o(1)$ throughout the rectangle.

For the horizontal edges a polynomial bound in $T$ suffices. Apply the [strip maximum principle estimate](CHERNOFF-LOCAL.md#bounding-the-change-of-argument-across-a-horizontal-segment) to $A(x)e^{(x+3d)^3/3}$ with $d=b_0/T^2$. Its modulus is $O(d^{-2})$ in $-3d\le\operatorname{Re}x\le M$ by exactly the same boundary bounds for any small $d$. Here $(x+3d)^3/3=x^3/3+O_{b_0}(1)$, giving the required polynomial bound on $E_T$.

Multiply $E_T$ by $\exp(w^2/(\log T)^3)$. This costs a bounded factor on the vertical edges and gives decay faster than any inverse polynomial on the horizontal edges. The maximum principle thus gives $E_T=o(1)$ uniformly for $-b_0\le\operatorname{Re}w\le B\log T$ and $|\operatorname{Im}w|\le\log T$. This proves (1) on compact sets and also controls the normalized error out to the right edge.

## One-sided exclusion and gaps

For $\operatorname{Re}w\ge-1/5$ the tail after the first term of $S_T$ divided by the first term has modulus at most
```math
e^{1/5}\sum_{k\ge1}(2k+1)^{-3/2}
\le e^{1/5}(3^{-3/2}+3^{-1/2})<1
```
by the decreasing integral test. Apply the normalized approximation on the real $w$ segment from $-1/5$ to $B\log T$ and the moving saddle estimate beyond it, using the known fixed strip containing all zeros. This proves the one-sided exclusion at height $T$, and conjugation gives the other half.

If no absolute disk constant existed, there would be $T_j\to\infty$ with no rescaled zero in $|w|\le j$. Extract a subsequence on which each phase $e^{iT_j^3/(3m^2)}$ converges. Absolute summability gives a locally uniform limit $S$ of the series and hence of the rescaled transforms. This is an entire function of exponential type. It is not identically zero: on the positive real axis $S(w)e^{-w}$ tends to its nonzero first coefficient. By Hurwitz it would be zero-free, so by Hadamard factorization it would be a single exponential $e^{aw+b}$. The positive-axis limit forces $a=1$ and determines the coefficient. But after subtracting that first exponential and dividing by $e^{w/9}$, the remainder tends on the positive axis to its nonzero second coefficient. This contradiction proves the disk bound. Centering such a disk at height $T+2C/T^2$ yields the forward gap estimate.

## Numerical diagnostic

Run [verify_microscopic.py](verify_microscopic.py) with `python-flint==0.9.0`. It compares 100,000 terms of $S_T(-8)$ with the first 240,000 Airy residues, both before and after replacing the Airy data by their leading asymptotics. The sums use ordinary complex floating-point arithmetic.

| Height | Absolute difference with Airy data | Absolute difference with leading data |
| ---: | ---: | ---: |
| 16 | 0.01599 | 0.0003315 |
| 24 | 0.01301 | 0.0000956 |
| 32 | 0.00947 | 0.0000388 |
| 40 | 0.01196 | 0.0000365 |
| 48 | 0.01374 | 0.0000390 |
| 56 | 0.01566 | 0.0000225 |

The Airy replacement can produce appreciable oscillating errors at finite heights. These comparisons test the phase and normalization numerically. They provide no certified convergence rate or starting height for the zero exclusion.
