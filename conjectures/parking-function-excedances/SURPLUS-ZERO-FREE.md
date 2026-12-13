# A zero-free region at the scale of the empty-space fraction

Let $m=n-r$, $h=r/n\to0$ and $nh^2\to\infty$. Set
```math
R_n(z)=\frac{E_{m,n}(e^{hz})}{\prod_{i=1}^m(i+(n-i)e^{hz})}.
```

**Theorem (research draft).** Locally uniformly in the open region
```math
\mathcal W=\{z=\alpha+i\beta:\ |\beta|+\max(\alpha,0)<2\},
\qquad R_n(z)/h\longrightarrow e(1-z/2).
```
Consequently the scaled distance $d_n=h^{-1}\min_{E_{m,n}(t)=0}|\log t|$ satisfies
```math
\sqrt2\le\liminf d_n\le\limsup d_n\le2.
```
Here the logarithm is principal. The lower bound follows because every closed disk centered at zero of radius less than $\sqrt2$ lies inside $\mathcal W$, the limit has no zeros there and the denominator has no zeros on bounded sets for large $n$. The upper bound is the [surplus crossover theorem](SURPLUS-CROSSOVER.md). Together these give the order of the nearest-root distance throughout $\sqrt n=o(r)$, $r=o(n)$.

## Suffix truncation

Use independent row weights proportional to $e^{hz\mathbf1_{j>i}}$ for preferences $1\le j\le n$. The resulting complex product measure of success is $R_n$. Write $S_k$ for the number preferring the last $k$ spots and $G_K$ for passing $S_k\le k$ through $k=K$. All estimates below are uniform on a fixed compact subset of $\mathcal W$. Put $g=1-\max(\alpha,0)/2$, so $g>0$ and $\beta^2/8<g^2/2$ with a uniform gap.

For $L$ terminal spots keep each spot separately and merge all outside choices in each row. Taking absolute values of these grouped masses gives a product of row totals $M_L$ times a probability law $Q_L$. The latter can be realized on the street by distributing the outside mass in proportion to the real weights at $\alpha$. Its row probabilities are within relative $O(h^2)$ of those at $\alpha$, since the modulus of the mean of a Bernoulli phase $e^{i\beta h B}$ differs from one by $O(h^2)$. In particular each spot has probability $(1+O(h))/n$ per row. Uniformly for $k\le L$,
```math
\mathbb E_{Q_L}S_k\le k(1-gh+O(h^2)).
```
For $\alpha\le0$ this follows from decreasing real row weights. Otherwise each spot's real load is at most $\sum_i e^{h\alpha}/(i+(n-i)e^{h\alpha})=1-h+\alpha h/2+O(h^2)$.

We will show that for $K\ge h^{-2}$, $K<L\le\min(n,(1+\delta)K)$ and sufficiently small fixed $\delta>0$, the modulus of the complex mass of the event
```math
G_K\cap\{S_k>k\text{ for some } K<k\le L\}
```
is bounded by $Ch e^{-c h^2 K}$ for some $c>0$. There are two estimates behind this claim.

## Cost of complex weights

Write $u=L/n$. First, before exploiting any cancellation between rows,
```math
\log M_L\le \frac{\beta^2h^2 L}{12}(2-u)+O(h^3 L).
```
Here are details of the expansion. In a real row at $\alpha$ let $p$ be the probability of hitting the last $L$ spots. Let $v$ and $v_0$ be the Bernoulli variances of the excedance indicator in the full row and conditional on missing those spots. The log of the absolute row total equals
```math
\log[p+(1-p)\sqrt{1-4v_0\sin^2(\beta h/2)}]
-\tfrac12\log[1-4v\sin^2(\beta h/2)].
```
When $p=1$ ignore the conditional term. This is $\beta^2h^2(v-(1-p)v_0)/2+O(h^4u)$ since $p=O(u)$ and $|v-v_0|\le p$ by the Bernoulli variance formula (the Taylor remainder difference is Lipschitz in the variance with constant $O(h^4)$). Replacing the real tilt by zero costs $O(hu)$ in the variance difference: the tilted variance as a function of the untilted Bernoulli parameter $x$ is $x(1-x)e^{h\alpha}/(1-x+xe^{h\alpha})^2$, a perturbation of size $O(h)$ also in first derivative, and the two untilted parameters differ by at most $u$. At zero tilt all differences are nonnegative by conditional variance. Extend the sum to all $n$ rows. Using $\sum_{i=1}^j(i/j)(1-i/j)=(j-1/j)/6$ for $j\ge1$ gives $L(2-u)/6$ for the sum when $L<n$, and at most that for $L=n$. This proves the estimate.

For $u\ge1/2$ this already costs at most $(\beta^2/8+o(1))h^2L$. To reach the same bound for $u<1/2$, group the first $l=\min(m,n-L)$ rows by their **number** $J$ of hits. Given a hit each such row is uniform among the last $L$ spots, so all the suffix events in question are insensitive to the labels of those hits. The following bound holds for any such event $A$ and any fixed $\xi>0$:
```math
|\mathbb P_z(A)|\le C_\xi e^{(\beta^2/8+\xi)h^2L} Q_L(A)+C_\xi e^{-c_\xi L}.
\tag{1}
```

To prove it let $a_i,b_i$ be the complex hit and miss masses in those $l$ rows. Under $Q_L$ the hit probabilities are $p_i=|a_i|/(|a_i|+|b_i|)=u(1+O(h))$. The relative phase is
```math
\theta_i=\arg(a_i/b_i)=\beta h\,i/(n-L)+O(h^2)
```
by expanding $L e^{hz}/(i+(n-L-i)e^{hz})$. Outside $|J-\sum p_i|\le\tau L$ for a small fixed $\tau>0$, the ordinary Bernoulli Chernoff bound costs $O(e^{-c_\tau L})$ even after multiplying by $M_L$.

For each remaining integer $j$ compare the degree-$j$ coefficients of $\prod(b_i+a_i w)$ and $\prod(|b_i|+|a_i| w)$. Their modulus ratio is unchanged if all hit masses are multiplied by the same positive number. Choose it so the new absolute hit probabilities $p_i'$ sum to $j$. This multiplier is $1+O(\tau)$ since the derivative of the summed probabilities with respect to log multiplier is $\sum p_i'(1-p_i')\asymp L$ near one. Thus $p_i'(1-p_i')=u(1-u)(1+O(h+\tau))$.

After normalizing the absolute factors the denominator coefficient is at least $c/\sqrt L$. Indeed the centered characteristic function of the new Bernoulli sum has modulus at most $e^{-cL t^2}$ for $|t|\le\pi$ by the sine formula above. At $t=x/\sigma$ with $\sigma^2=\sum p_i'(1-p_i')\asymp L$, its log is $-x^2/2+O(|x|^3/\sqrt L)$ for fixed $x$ by the Bernoulli Taylor expansion. Fourier inversion at the integer mean and dominated convergence give the bound.

For the numerator use the integral of the modulus of the characteristic product with phases $t+\theta_i$. Outside $|t|\le\tau$ in $[-\pi,\pi]$ this is exponentially small in $L$. Inside, the integrand is at most
```math
\exp\left(-\tfrac12(1-O(\tau+h))u(1-u)\sum_{i=1}^l(t+\theta_i)^2\right).
```
Complete the square about the average phase and integrate the Gaussian. The factor $O(1/\sqrt L)$ cancels the denominator scale. Since $l/(n-L)=1+O(h)$, the empirical phase variance is $\beta^2 h^2/12+O(h^3)$ by summing squares of the arithmetic progression. The coefficient ratio is therefore at most
```math
C\exp\left(-h^2 L\left[\beta^2(1-u)^2/24-O(\tau+h)\right]\right).
```
Summing over the retained $j$ and taking absolute values for the remaining rows now gives (1), since $(2-u)/12-(1-u)^2/24=(3-u^2)/24\le1/8$. Choose $\tau$ small in terms of $\xi$, then take $n$ large.

## A late violation under the absolute probability law

For the rest of this section probabilities and expectations use $Q_L$. Write $B$ for some $S_k>k$ with $K<k\le L$. For any sufficiently small fixed $\xi>0$, by choosing $\delta$ small enough we have
```math
Q_L(B)\le C_\xi\exp(-(g^2/2-\xi)h^2 K).
```
Indeed let $W$ be the maximum absolute centered count of initial segments of the next $L-K$ spots, counting backwards from the end of the street after skipping the last $K$. By the [signed partial sum estimate](MESOSCOPIC.md#estimating-the-maximum),
$\mathbb E e^{sW}\le C\exp(C\delta K s^2)$ for $0\le s\le1$. The proof there requires only independent rows and expected block count at most a constant times the block length, both valid here. On $B$ we have
$S_K-\mathbb E S_K+W\ge(g-O(h))hK$ by the load bound. Fix a small $\lambda>0$. The probability that $S_K-\mathbb E S_K\ge(g-2\lambda)hK$ is at most
$\exp(-((g-2\lambda)^2/2-O(h))h^2K)$ by the Bernoulli exponential bound, using parameter $(g-2\lambda)h$ and $\mathbb E S_K\le K$. For $W\ge\lambda hK$ take $s=\lambda h/(2C\delta)$, giving exponent $-\lambda^2 h^2K/(4C\delta)$. Choose $\lambda$ small first, then $\delta$ small and $n$ large.

We need the small prefactor from passing the first $K$ tests as well. Split off from each row a component with mass $(1-C_0h)/n$ at each of the last $K$ spots and zero elsewhere, using the uniform row lower bound. Independently choose components and let $U$ count the rows using this component. Reveal the component choices and all other preferences. This determines $B$ since the $U$ remaining preferences all belong to every suffix under consideration. Given the revealed data their positions are independent uniform among the last $K$ spots. Passing $G_K$ requires that these alone park there, whose probability by the [circular count](HALF-DENSITY.md#exact-summation-over-the-terminal-spaces) is
```math
f_K(U)=\left(1-\frac{U}{K+1}\right)_+(1+1/K)^U
\le e\,\frac{(K+1-U)_+}{K+1}.
```
Here $U$ is binomial before revealing, with mean $K(1-O(h))$. For each fixed $p>1$ the centered $L^p$ norm is $O_p(\sqrt K)$ by integrating the Bernoulli tail bound $2\exp(-c\min(x^2/K,x))$. Since $K\ge h^{-2}$, the $L^p$ norm of $f_K(U)$ is $O_p(h)$. Hölder's inequality gives
```math
Q_L(G_K\cap B)\le\mathbb E[\mathbf1_B f_K(U)]
\le C_p h\, Q_L(B)^{1-1/p}.
```
This also gives $Q_K(G_K)\le Ch$ by the same splitting with $L=K$ and no late event.

Now choose $\xi$ small, $p$ large and $\delta$ sufficiently small that
$(1-1/p)(g^2/2-\xi)>(1+\delta)(\beta^2/8+\xi)$ uniformly on the compact set. Applying (1) proves the asserted $Ch e^{-ch^2K}$ bound for $|\mathbb P_z(G_K\cap B)|$. The extra $e^{-c_\xi L}$ is absorbed since $K\ge h^{-2}$. Starting at $K=\lceil A/h^2\rceil$ for fixed $A\ge1$, iterate to $\min(n,\lfloor(1+\delta)K\rfloor)$ until reaching $n$. Telescoping the event masses and summing the geometrically spaced bounds gives
```math
|R_n(z)-\mathbb P_z(G_K)|\le Ch e^{-cA}.
\tag{2}
```
For $A=1$, $M_K=O(1)$ and $Q_K(G_K)=O(h)$, so $R_n/h$ is locally bounded on the region.

## Identifying the limit

Take real $0<z<2$ and fixed $A\ge1$. Now $K=\lceil A/h^2\rceil=o(n)$. In each row replace the probabilities at the last $K$ spots by their minimum, or by their maximum, putting the remaining mass outside the block. Both replacements are feasible since $K=o(n)$. By coupling the added or removed preferences with the outside category, the two success probabilities bracket $\mathbb P_z(G_K)$. For either replacement let $J$ count the hits. Given the hitting rows, their choices are uniform independent on the block, so the probability is $\mathbb E f_K(J)$.

The common spot probabilities sum over rows to $1-(1-z/2)h+o(h)$ in either model. Indeed the maximum gives $\sum_i e^{hz}/(i+(n-i)e^{hz})$ and the minimum changes at most $K$ rows by $O(h/n)$ each. Thus $\mathbb E J=K(1-gh+o(h))$, $\operatorname{Var}J\le K$. The function $f_K$ extended to nonnegative reals is Lipschitz with constant $O(1/K)$ by direct differentiation on either side of the cutoff. Consequently
```math
h^{-1}\mathbb E f_K(J)=h^{-1} f_K(\mathbb E J)+O(A^{-1/2})
=e g+o(1)+O(A^{-1/2}).
```
Take $n\to\infty$ and then $A\to\infty$ in (2). This proves convergence to $e(1-z/2)$ on the real interval. On every bounded subdomain the denominators are nonzero for all sufficiently large $n$. Normal family compactness on an exhaustion and the identity theorem on the connected region now give the stated locally uniform complex convergence.

## A correction to every fixed cumulant

Let $X$ count strict preference excedances in a uniform parking word and $X_0$ count them for independent uniform preferences before conditioning. For each fixed $j\ge1$, the cumulants satisfy
```math
h^j(\kappa_j(X)-\kappa_j(X_0))\longrightarrow
-\frac{(j-1)!}{2^j}.
```
Indeed the quotient of the two moment generating functions at $hz$ is $R_n(z)/R_n(0)$. On a small disk about zero the analytic logarithms vanishing at zero converge to $\log(1-z/2)$, so derivatives converge by Cauchy's formula. In particular conditioning lowers the mean by $(1+o(1))n/(2r)$ and the variance by $(1+o(1))n^2/(4r^2)$.

## Finite checks

Run `python3 verify_zero_free.py`. The [verifier](verify_zero_free.py) compares the row grouping with direct word enumeration at $t=1+i$ for every $1\le m<n\le6$ and every suffix cutoff. It uses unnormalized Gaussian integer weights on both sides. It also checks the finite variance sums through $n=50$, including the effect of subtracting the mean phase when all $n-L$ regular rows are present. The tests cover these identities. The uniform limiting estimates use the arguments above.
