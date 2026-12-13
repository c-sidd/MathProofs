# A determinantal limit for zeros of the reciprocal Airy transform

**Theorem (research draft).** Let $A$ be the [reciprocal Airy transform](CHERNOFF-ZEROS.md#the-reciprocal-airy-integral). Choose a height $Y$ uniformly in $[T,T+1]$, and let $N=N(T)$ be any deterministic scale satisfying
```math
N\to\infty,\qquad \log N=o(\log T).
```
For example take $N=\log T$. Observe the zeros $x$ of $A$ in coordinates
```math
z=\frac{Y^2}{N^2}(iY-x),\qquad \operatorname{Re}z>0.
```
As $T\to\infty$ the point process on this open half-plane converges in distribution, in the local vague topology, to the determinantal process with kernel
```math
K(z,w)=\frac1{\pi(z+\bar w)^2}
```
relative to plane area. The only random input is the height. This is a simultaneous limit in height and scale. Compact observation regions stay a positive distance from the boundary in the new coordinate.

For the limiting parking function $P$ use $x=-2^{-5/3}z_{\rm parking}$, and for the entire Chernoff density use $x=2^{1/3}t$ on the negative-real-part side of its argument $t$. The other Chernoff factor has no zeros there at large heights by the [one-sided exclusion](MICROSCOPIC.md). This theorem does not take a simultaneous limit in the size of finite parking polynomials.

For example the limiting probability that the disk $|(z-1)/(z+1)|<1/2$ contains no points is
```math
\prod_{k\ge1}(1-4^{-k})=0.6885375371\ldots .
```
In the limiting process the two-point intensity divided by the product of one-point intensities is $1-(1-|\frac{z-w}{z+\bar w}|^2)^2$. In particular nearby points repel. These formulas describe the limiting law. Convergence of unsmoothed finite-height correlation densities is not assumed.

## The analytic limit and why the scale moves

We prove convergence in law, locally uniformly on the right half-plane, of
```math
G_T(z)=\frac{N}{2iY} A(iY-N^2z/Y^2)
```
to a centered circular Gaussian analytic function with covariance $1/(4(z+\bar w))$. The [microscopic expansion](MICROSCOPIC.md) by itself only controls fixed compact sets in its coordinate. The next step establishes the additional uniformity required here.

Put $c_m=(-i)^{(m-1)/2}m^{-3/2}$ for positive odd $m$. On every compact subset of the half-plane, uniformly in $Y\in[T,T+1]$,
```math
G_T(z)=N\sum_{m\le N^4,\ m\text{ odd}}
c_m\exp\left(\frac{iY^3/3-N^2 z}{m^2}\right)+o(1).
\tag{1}
```
We give details of the error control. Use the residue replacement and Poisson summation from [the odd-frequency calculation](MICROSCOPIC.md#from-airy-residues-to-oscillatory-integrals) with $w=-N^2z$. The argument of $A$ still has negative real part and modulus $O(T)$, so the replacement costs $O(NT^{-3/8})$ after normalization. The resulting integrals are
```math
I_m=\int_0^\infty\chi(b)b^{3/2}
 e^{-N^2 z b^2/Y^2} e^{i(Yb^2-2mb^3/3)}\,db
```
with coefficients $-2e^{-i\pi m/4}/\sqrt\pi$ before normalization, for positive and negative odd $m$.

The [dyadic estimates](MICROSCOPIC.md#uniform-summation-of-the-saddles) hold uniformly here. On $b=B u$ with $u$ in a fixed compact interval of positive reals, derivatives of $e^{-N^2 z B^2 u^2/Y^2}$ are uniformly bounded since $\operatorname{Re}z$ is bounded below by a positive constant and $|z|$ is bounded above. Two integrations by parts on noncomparable blocks cost $O(1/Y)$ summed over all such blocks and frequencies. The comparable blocks $mB\asymp Y$, $m>0$, contribute $O(Ym^{-3/2})$ per frequency. Discarding $m>N^4$ thus costs $O(N^{-1})$ after normalization.

For each retained positive frequency rescale $b=Yu/m$ near its saddle. The integral on a fixed smooth cutoff about $u=1$ is
```math
(Y/m)^{5/2}\int \chi_1(u)u^{3/2}e^{-N^2zu^2/m^2}
 e^{i\Lambda(u^2-2u^3/3)}\,du,
\qquad \Lambda=Y^3/m^2.
```
Take $\chi_1=1$ near one and supported in $(1/2,3/2)$. The original cutoff is identically one here eventually, since $N^4=T^{o(1)}$. All fixed-order amplitude derivatives are uniformly bounded by the same real-part argument. Stationary phase gives the leading term
$\sqrt\pi Y m^{-3/2} e^{(iY^3/3-N^2z)/m^2-i\pi/4}$
with error $O((Y/m)^{5/2}\Lambda^{-3/2})=O(m^{1/2}/Y^2)$. Summing the normalized errors costs $O(N^7/Y^3)$. The remaining parts on comparable blocks are nonstationary away from this cutoff and satisfy the earlier two-integration bound. Combining the phases gives (1).

## Averaging at a random height

For any real $\omega\ne0$, integration by parts gives
```math
\left|\int_T^{T+1} e^{i\omega y^3/3}\,dy\right|
\le C/(T^2|\omega|).
```
In a mixed moment of fixed total degree $k$ of the sum in (1) at finitely many points, each frequency is a signed sum of $k$ reciprocal squares with denominators $m\le N^4$. If nonzero it has modulus at least $N^{-8k}$ by clearing denominators. The absolute coefficient sum for any one evaluation is $O(N)$, so the total error in retaining only exact relations is $O_k(N^{9k}/T^2)=o(1)$. This is where subpower growth of $N$ is used.

For clarity, first truncate further to $bN\le m\le BN$ for fixed $0<b<B$. The [minimal relation count](RECIPROCAL-TAIL.md#counting-the-relations-that-survive-averaging) shows that every partition involving a minimal block of size at least three contributes $o(1)$, since each coefficient is $O_b(N^{-1/2})$. Only pairings of identical indices with opposite signs survive. Repeated indices among pairs cost $o(1)$ by losing a free summation. Thus the joint moments are the circular Gaussian pairing moments with covariance given by the limit of the diagonal sums. This proves finite-dimensional convergence on each truncation by moment determinacy.

The mean-square error of omitting the remaining terms up to $N^4$ is the omitted diagonal sum plus $o(1)$ by the same averaging estimate at degree two. As $b\downarrow0$, $B\uparrow\infty$ after $T\to\infty$, this error vanishes, since the full diagonal limit for $z,w$ is
```math
\lim N^2\sum_{m\le N^4,\ m\text{ odd}}m^{-3}e^{-N^2(z+\bar w)/m^2}
=\frac12\int_0^\infty x^{-3}e^{-(z+\bar w)/x^2}\,dx
=\frac1{4(z+\bar w)}.
```
The Riemann sums at $w=z$ are uniformly bounded on compact sets by comparison with the integrable envelope using the smallest real part. This also gives locally bounded second moments for $G_T$ by (1).

For each compact set, the squared supremum of an analytic function there is bounded by a constant times its squared modulus integrated on a slightly larger relatively compact open set, by the disk submean inequality. Thus the suprema have bounded second moments. On a compact exhaustion, choose successive bounds with summable failure probabilities of arbitrarily small total. Montel compactness gives tightness, so the finite-dimensional limits identify the analytic limit.

## From analytic functions to zeros

Let $g(u)=\sum_{j\ge0}\xi_j u^j$ with independent standard circular Gaussian coefficients of second moment one. Then
```math
G(z)=\frac1{\sqrt2(z+1)}g\left(\frac{z-1}{z+1}\right)
```
has the covariance just computed by geometric summation, and zero unconjugated covariance. It therefore realizes the limiting analytic law. It is almost surely not identically zero. Taking zeros with multiplicities is continuous in the local vague topology at each such analytic function by Rouché's theorem on isolating disks. This transfers the convergence in law to zeros.

[Peres and Virág](https://arxiv.org/abs/math/0310297) identify the zeros of $g$ as the disk determinantal process with kernel $1/(\pi(1-u\bar v)^2)$ and give the centered disk count as a sum of independent Bernoulli variables with parameters $r^{2j}$, $j\ge1$. Under $u=(z-1)/(z+1)$ multiply the kernel by $u'(z)\overline{u'(w)}$ to obtain $K$. The two-point formula follows from its two-by-two determinant. The limiting process has zero probability of a point on the stated circle by its area intensity, so the disk count converges in distribution and its empty probability converges as claimed.

## Numerical diagnostic

Run [simulate_bergman.py](simulate_bergman.py) with NumPy. It uses the finite odd-frequency model, truncating at $64N$ and sharing one randomly sampled time across all terms per trial. It uses 128 boundary samples for the winding estimate, then compares with 64. This is a simulation of the phase sums, not direct quadrature of $A$ at large heights. The sampled time is uniform over a long finite interval, a numerical proxy for phase averaging.

| Scale $N$ | Empty fraction in 2,000 trials | Mean count | Mesh disagreements |
| ---: | ---: | ---: | ---: |
| 8 | 0.6735 | 0.3445 | 3 |
| 32 | 0.6955 | 0.3250 | 2 |
| 128 | 0.6735 | 0.3500 | 2 |
| 256 | 0.6900 | 0.3300 | 1 |

The limiting empty probability is about 0.68854 and the limiting process has mean count $1/3$. Truncation, mesh errors and sampling variability limit these comparisons. The proof uses no simulated values.

## Direct check on the Airy transform

A separate [finite-height certificate](BERGMAN-CHECK.md) encloses the empty probability for $Y$ uniform on $[12,13]$ and $N=5$ between $29500/40960$ and $29502/40960$. It uses Airy residues and covers the whole height interval. The asymptotic theorem supplies no convergence rate at these parameters.
