# Recurring zeros away from the imaginary axis

Let $P(z)=eD(z/2)/2$ be the [parabolic parking limit](PARABOLIC-WINDOW.md). Its zeros correspond to those of the reciprocal Airy transform $A(x)$ by $z=-2^{5/3}x$.

**Computer-assisted theorem (research draft).** Every zero of $P$ satisfies $\operatorname{Re}z<1.28744$. In the band
```math
1.26442<\operatorname{Re}z<1.28744
```
there are simple zeros at bounded vertical gaps. In particular the number of distinct simple zeros in this band in $|z|\le R$ is $\Theta(R)$. This makes the [linear exceptional-count bound](CHERNOFF-ZEROS.md) sharp even though the total count is asymptotic to $R^3/(96\pi)$.

For the entire continuation of the Chernoff density $p(t)=D(2t)D(-2t)/2$, the corresponding two bands are $0.316105<|\operatorname{Re}t|<0.32186$. Each contains order $R$ distinct simple zeros in $|t|\le R$. Indeed the opposite factor has only finitely many zeros there by the [saddle estimate](CHERNOFF-ZEROS.md#the-saddle-side), so only finitely many of the simple zeros can become multiple in the product.

These statements concern the limiting entire functions. For the finite parking polynomials, each fixed finite collection of these simple zeros transfers to nearby roots in the scaled coordinate by the parabolic window theorem. The required street length may depend on the collection.

## An off-axis certificate

Write $-a_j$ for the negative Airy zeros in order of increasing modulus. In $\operatorname{Re}x<0$, normalize the [residue expansion](CHERNOFF-ZEROS.md#the-residue-side) by its first term:
```math
F(x)=\operatorname{Ai}'(-a_1)e^{-a_1x}A(x)
=1+\sum_{j\ge2} c_j e^{d_j x},\quad
d_j=a_j-a_1,\quad c_j=\frac{\operatorname{Ai}'(-a_1)}{\operatorname{Ai}'(-a_j)}.
```
The [Arb certificate](certify_chernoff_band.py) uses the first 1000 roots at 192-bit precision. Run it with Python and `python-flint==0.9.0` installed.

Here is a tail estimate independent of any asymptotic error constants. For $f(t)=\operatorname{Ai}(-t)$ the Airy equation gives $(f'^2+tf^2)'=f^2$. Thus $|c_j|\le1$. Between any two successive zeros up to $a_j$, integration by parts gives $\int f'^2=\int tf^2\le a_j\int f^2$. The Dirichlet Poincaré inequality makes their separation at least $\pi/\sqrt{a_j}$. Consequently $a_j\ge(\pi(j-1))^{2/3}$.

Put $b=0.39$, $N=1000$ and $Y=(\pi(N-1))^{2/3}$. Uniformly on $\operatorname{Re}x\le-b$ the absolute tail after $N$ is bounded by
```math
\int_{N-1}^\infty e^{-b((\pi s)^{2/3}-a_1)}\,ds
\le \frac{3}{2\pi}e^{-b(Y-a_1)}(Y/b+1/b^2)<10^{-30}.
```
The first inequality bounding the sum is the decreasing integral test. For the displayed integral substitute $y=(\pi s)^{2/3}$ and use $\sqrt y\le y$.

The verifier checks that $\sum_{j=2}^N|c_j|e^{-0.405518d_j}$ plus this tail is strictly less than one. Thus $F$ is nonzero throughout $\operatorname{Re}x\le-0.405518$. For the other side of the bound set
```math
x_0=-0.398267646556237558840905975465
+5519551.311054285432397700108716106668\,i,
\qquad \eta=10^{-20}.
```
With $F_N$ the truncation including the constant term, the script checks
```math
\eta|F_N'(x_0)|-|F_N(x_0)|
-\frac{\eta^2}2\sum_{j=2}^N |c_j|d_j^2 e^{-b d_j}
-\text{tail bound}>10^{-20}.
```
The disk lies entirely in $\operatorname{Re}x<-b$. Taylor's formula along each radius and Rouché's theorem against the linear term give one simple zero in the disk and $|F|>10^{-20}$ on its boundary. Scaling verifies both decimal bounds in the theorem.

## Why these zeros recur

The argument needs no assumption about rational relations among the Airy zeros. The tail above contributes less than $2\cdot10^{-30}$ to $F(x+ik)-F(x)$ for every integer $k$ on the disk. For the finite sum write
$g=(e^{id_2},\ldots,e^{id_N})$ in the product of unit circles. If $g^k$ is sufficiently close to the identity, the difference of finite sums is uniformly less than $10^{-20}/2$, by the triangle inequality.

Such integers $k$ occur in every sufficiently long interval. In fact the closure of the integer powers of $g$ is compact. Cover it by translates of the chosen open identity neighborhood by integer powers, and take a finite subcover indexed by $j_1,\ldots,j_s$. For every integer $m$, some $k=m-j_i$ is a return. Thus the distance to a return is at most $\max_i |j_i|$.

Rouché's theorem now puts exactly one simple zero in every returned disk centered at $x_0+ik$. These disks are disjoint for distinct integers. They give a linear lower bound, and the upper bound follows from the strip count. The bounded-gap argument is qualitative and gives no practical estimate of the waiting time between returns.

## A limiting horizontal distribution away from the axis

There is also a well-defined average density for continuous weighted counts. In the $x$ coordinate, for every continuous compactly supported $w$ on $(-\infty,0)$, the limit
```math
\lim_{T\to\infty}\frac1T
\sum_{F(x)=0,\,s\le\operatorname{Im}x<s+T} w(\operatorname{Re}x)
```
exists uniformly in the starting height $s$, counting multiplicities. It is positive for any nonnegative $w$ bounded below by a positive constant on the horizontal projection of the certified disk.

To see this, take the closure $H$ of the continuous flow $(e^{id_j y})_{j\ge2}$ in the product of circles. For $v\in H$ put $F_v(x)=1+\sum c_j v_j e^{d_j x}$. This depends continuously on $v$ in local uniform convergence by the summable tail bound on every closed left half-plane strictly left of zero. No member is identically zero by first-term dominance. Take a continuous nonnegative function $k$ supported in $[-1,1]$ of integral one. The sum over zeros of $F_v$ weighted by $w(\operatorname{Re}x)k(\operatorname{Im}x)$ is continuous in $v$: enclose the compact support in a rectangle with zero-free boundary for the member in question, then use convergence of the finite multiset of roots inside by Rouché.

By Stone–Weierstrass this continuous function on $H$ is uniformly approximable by polynomials in finitely many coordinates and their conjugates. Along the flow each polynomial becomes a finite sum of real-frequency exponentials, whose time averages converge uniformly in the starting height. Thus the smoothed count has the same uniform convergence property. Integrating the translates over $[s,s+T]$ differs from the sharp count only within one unit of the endpoints. Those terms are uniformly bounded by the fixed-height disk bounds in the [residue argument](CHERNOFF-ZEROS.md#the-residue-side), so division by $T$ proves the claim. Positivity follows from the bounded-gap returns.
