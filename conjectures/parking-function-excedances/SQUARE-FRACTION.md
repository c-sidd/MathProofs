# An explicit nonreal fraction at full occupancy

**Theorem (research draft).** Suppose $m\le n$, $m\to\infty$ and $m/n\to1$. If $N_{m,n}$ counts nonreal roots of the strict preference-excedance polynomial $E_{m,n}$ with multiplicity, then
```math
\liminf N_{m,n}/m\ \ge\ 7.26/2893\ >\ 1/400.
```
This gives an explicit constant at the square endpoint of the [density dichotomy](DENSITY-DICHOTOMY.md). It gives neither a starting size nor a claim of optimality.

## The two real exponential rates

Set $t=(1+x)/(1-x)$ and $B(x)=((1-x)/n)^m E_{m,n}(t)$. For $-1<x<1$ we have
```math
\frac1m\log B(x)\longrightarrow F(x)=
\begin{cases}
\frac12\int_{-1}^1\log(1+ux)\,du & x\le0,\\
\log(x/\operatorname{atanh}x) & x>0.
\end{cases}
```
For $t\le1$ the weighted parking probability is between $1/n$ and one by stochastic domination of the preferences by uniform ones and the ordinary parking count. The unrestricted normalized product has factors $1+(1-2i/n)x$, giving the integral by Riemann sums.

For $t>1$ introduce independent preferences with probabilities
```math
p_{ij}=t^{\mathbf1_{j>i}+(i-j)/n}/Z,\qquad Z=\sum_{k=0}^{n-1}t^{k/n}.
```
The exponent is the residue of $i-j$ modulo $n$ divided by $n$. Thus the full $n$-row array is doubly stochastic. With $D=\sum_{i=1}^m(i-w_i)$ we have
$E_{m,n}(t)=Z^m\mathbb E[t^{-D/n}\mathbf1_{\rm success}]$.
Success implies $D\ge-m(n-m)$ by the sorted preference test. This gives an upper bound $\exp(o(n))$ on the expectation.

For the lower bound sample all $n$ rows. With probability tending to one, each prefix count differs from its mean (the prefix length) by at most $h=\lceil n^{3/4}\rceil$, by Hoeffding's inequality and a union bound. Thus the sorted entries $v_j$ satisfy $|v_j-j|\le h$. Replace each entry $w$ by $\max(1,w-h)$. The resulting word parks, since its sorted entries are between $j-2h$ and $j$. Its full displacement is at most $2nh$. Dropping the last $n-m$ rows preserves success and leaves $D\le2nh+n(n-m)$.

The replacement has subexponential cost. At most $2h+1$ entries map to one by the prefix bound, so each image has at most $(h+1)^{2h+1}$ preimages among these words. A row loses a factor of at most $t$ in probability, and only if $i<w_i\le i+h$. The expected number of such rows is at most $th$ since $p_{ij}\le t/n$. Restrict also to words with at most $4th$ such rows, retaining probability at least $1/2$ for large $n$ by Markov's inequality. Hence the full image event has probability at least $t^{-4th}(h+1)^{-2h-1}/2=\exp(-o(n))$. Its projection onto the first $m$ rows has at least this probability. This proves the matching exponential lower bound.

Now $Z/n\to(t-1)/\log t$, giving the second formula for $F$. On any compact subinterval the logarithmic convergence is uniform, since $B$ is a positive sum of products of $m$ factors $1\pm x$ times $n^{-m}$ and the normalized log derivatives are uniformly bounded there.

## A polynomial test for nonreal roots

Put $b=41/50$, $c=-3/20$, $x=c+b\cos\theta$. The degree of $B$ is at most $m$. To allow any degree drop, use $m$ roots $r$ in the $x$ coordinate counted on the sphere, padding with infinity. For each finite $r$ choose $q$ with
```math
(r-c)/b=(q+q^{-1})/2,\qquad |q|<1.
```
This is unique since $B$ is positive on the integration interval. Set $q=0$ at infinity. Real roots give real $q$. The number of nonreal roots is unchanged by the real fractional linear substitution and padding, since the only extra finite roots can be at $x=1$.

For $k\ge1$, factoring $B$ and expanding $\log|1-q e^{\pm i\theta}|$ gives
```math
\frac1m\sum_r\operatorname{Re}(q^k)=
-\frac{k}{\pi}\int_0^\pi \frac{\log B(c+b\cos\theta)}m\cos(k\theta)\,d\theta.
```
Indeed each linear factor contributes a constant plus the two logarithms, whose combined cosine coefficient is $-2\operatorname{Re}(q^k)/k$.

Choose $p(q)=(40q^3+15q^2-9q-1)^2=\sum p_k q^k$ and $K(\theta)=\sum_{k=1}^6 k p_k\cos(k\theta)$. Real $q$ give $p(q)\ge0$. On the unit circle with $u=\operatorname{Re}q$,
```math
|p(q)|=2657+1188u-1500u^2-320u^3\le2893.
```
For negative $u$ the linear and cubic terms together are nonpositive. For positive $u$ drop the cubic and maximize the quadratic. The same bound holds in the disk by the maximum principle. Consequently
```math
-2893\,N_{m,n}/m\le\frac1m\sum_r\operatorname{Re}p(q)
\longrightarrow 1-\frac1\pi\int_0^\pi F(c+b\cos\theta)K(\theta)\,d\theta.
```
The integral including the $1/\pi$ factor lies between $8.26$ and $8.28$ by the rational calculation below. This proves the claim.

## Reproducing the integral certificate

Run `python3 verify_square_fraction.py`. The [verifier](verify_square_fraction.py) uses integer and rational arithmetic. Here are the error bounds and recurrences.

On the negative side $F=-\sum_{j\ge1} x^{2j}/(2j(2j+1))$. On the positive side $F=-\log H(x^2)$ with $H(z)=\sum_{j\ge0} z^j/(2j+1)$. The coefficients of $\log H$ are in $[0,1]$. Indeed write $H=1/(1-U)$ with $U(0)=0$. The coefficients of $U$ are nonnegative by induction. For $h_j=1/(2j+1)$ the ratios $h_j/h_{j-1}$ increase, so
$\sum_{k=1}^{j-1}U_k h_{j-k}\le(h_j/h_{j-1})\sum_{k=1}^{j-1}U_k h_{j-1-k}=h_j$
for $j\ge2$. Now $\log H=\sum_{k\ge1}U^k/k$ is coefficientwise bounded by $H$. Compute its coefficients by $H(\log H)'=H'$. Since $|x|\le0.97$ and $\sum k|p_k|<20000$, stopping both series after $j=340$ costs at most $20000(0.97)^{682}/(1-0.97^2)$ in the normalized integral.

Expand the kernel by the Chebyshev recurrence in $(x-c)/b$. Use moments $I_k=\pi^{-1}\int_0^a x^k\,d\theta$ for $a=\pi$ and $a=\arccos(15/82)$, where the latter interval is the positive side. We have $I_0=a/\pi$, $I_1=cI_0+b\sin(a)/\pi$. Integrating the derivative of $b\sin\theta\, x^{k-1}$ gives
```math
kI_k=(2k-1)cI_{k-1}+(k-1)(b^2-c^2)I_{k-2}\qquad(k\ge2),
```
since the boundary terms vanish. Keep coefficients of the two irrational constants separate until the final sum. Bound $\pi$ by Machin's identity with alternating arctangent sums, $\arcsin(15/82)$ by its first 24 terms and a geometric tail, and $\sqrt{6499}/82$ by integer square root bounds. This encloses the integral without floating-point quadrature.
