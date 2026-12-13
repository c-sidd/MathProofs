# Counting Chernoff zeros in shrinking height intervals

Let $A(x)$ be the [reciprocal Airy transform](CHERNOFF-ZEROS.md#the-reciprocal-airy-integral). For each function $f$, let $H_f(T)$ count zeros with $0<\operatorname{Im}z\le T$, with multiplicity. All functions below have real symmetry, no real zeros and all zeros in a fixed vertical strip.

**Theorem (research draft).** As $T\to\infty$,
```math
H_f(T)=c_f T^3+O(T\sqrt{\log T}).
```

| Function | $c_f$ |
| --- | ---: |
| Reciprocal Airy transform $A$ | $1/(6\pi)$ |
| Brownian boundary derivative $D$ | $1/(24\pi)$ |
| Parking limit $P(z)=eD(z/2)/2$ | $1/(192\pi)$ |
| Entire Chernoff density $p$ | $2/(3\pi)$ |

Consequently, if $w=o(T)$ and $wT/\sqrt{\log T}\to\infty$, the number of zeros at heights in $(T,T+w]$ is asymptotic to $3c_f T^2w$. The gap to the next higher zero is $O(\sqrt{\log T}/T)$, by taking a sufficiently large constant times this scale. These estimates concern the limiting functions, with no uniform transfer to finite parking polynomials asserted.

There is also a one-sided bound. All high zeros $x$ of $A$ satisfy
```math
\operatorname{Re}x\le C\frac{\log|\operatorname{Im}x|}{|\operatorname{Im}x|^2}.
```
For $P$ and $D$ the sign is reversed by the change of variable. On the other side, [recurring zeros](CHERNOFF-BAND.md) stay a fixed distance from the axis.

The [odd-frequency expansion](MICROSCOPIC.md) further resolves individual spacing scales. It gives an $O(T^{-2})$ gap bound and confines all sufficiently high zeros of $A$ to the left of the imaginary axis.

## Moving the saddle contour toward the axis

Write $x=a+iT$ with $T>0$. Fix any $M>1$. We strengthen the [fixed half-plane saddle estimate](CHERNOFF-ZEROS.md#the-saddle-side) to
```math
e^{x^3/3}A(x)=2x(1+o(1)),\qquad
C_0\log T/T^2\le a\le M,
\tag{1}
```
uniformly for a sufficiently large absolute $C_0$. Constants in the error bounds may depend on $M$.

First we need a bound as the contour approaches the poles. With $v=a+ib$, $0<a\le M$, put
```math
J(v)=\frac{e^{-2v^3/3}}{\operatorname{Ai}(v^2)}.
```
We claim
```math
|J(v)|\le C_M(1+|b|)^{1/2}(1+1/a).
\tag{2}
```
For bounded $b$ this follows by compactness and simple poles on the imaginary axis. For large positive $b$ use the [Airy connection formula](https://dlmf.nist.gov/9.2.E12) with $\omega=e^{2\pi i/3}$, writing $\operatorname{Ai}(v^2)$ as the sum of $-\omega\operatorname{Ai}(\omega v^2)$ and $-\bar\omega\operatorname{Ai}(\bar\omega v^2)$. At $a=0$ the terms have equal modulus. As $a$ increases from zero the log modulus of the first minus that of the second has derivative
```math
-4\operatorname{Re}(v^2)+O_M(1/b)=4(b^2-a^2)+O_M(1/b).
```
Indeed the rotated arguments stay near angles $-\pi/3$ and $\pi/3$, so the [Airy and derivative expansions](https://dlmf.nist.gov/9.7) give logarithmic derivatives in $a$ of $-2v^2+O(1/b)$ and $2v^2+O(1/b)$ respectively. Thus the second modulus divided by the first is at most $e^{-2ab^2}$ for large $b$. The first term is $v^{-1/2}e^{-2v^3/3}(1+O_M(b^{-3}))/(2\sqrt\pi)$ by the same expansion. Subtracting moduli proves (2), since $(1-e^{-2ab^2})^{-1}=O(1+1/a)$. Conjugation covers negative $b$. Moreover for $|b|\ge T/2$ in the range of (1),
```math
J(v)=2\sqrt\pi\,v^{1/2}(1+O_M(T^{-3})),
\tag{3}
```
by taking $C_0$ large enough. Here the principal square root is used.

For each $a>0$ the earlier contour deformation is valid, since the height of the joining segments tends to infinity with $x$ held fixed. It gives
```math
e^{x^3/3}A(x)=\frac1\pi\int_\mathbb R
 (x+iu)J(x+iu)\,e^{-xu^2-2iu^3/3}\,du .
```
For $|u|>T/2$ use (2) and $e^{-a u^2}\le T^{-C_0/8}e^{-a u^2/2}$. The remaining integral is $O_M(T^{9/2})$ since $1/a\le T^2$ and the amplitude is bounded by $C_M T^2(T+|u|)^{3/2}$. Thus $C_0=100$ suffices. For $|u|\le T/2$ use (3), whose integrated error is $O_M(T^{-1/2})$.

After extracting $2x^{3/2}/\sqrt\pi$, it remains to evaluate
```math
\int_{-T/2}^{T/2} (1+iu/x)^{3/2} e^{-xu^2-2iu^3/3}\,du.
```
Put $d=T^{-1/3}$. For $|u|\le d$ replacing the amplitude by one and dropping the cubic costs $O(d^2/T+d^4)$. On $d\le|u|\le T/2$ integrate by parts against the full exponential. Its exponent has derivative $-2u(x+iu)$ of modulus at least $T|u|$, and second derivative $O_M(T)$. The amplitude is bounded with derivative $O(1/T)$. Endpoint and integral bounds therefore give $O_M(1/(Td))$. The same integration by parts bounds the tails of the pure Gaussian outside $[-d,d]$ by $O(1/(Td))$. Hence the integral is $\sqrt\pi/\sqrt x+o(T^{-1/2})$, proving (1). Combining with the fixed half-plane result proves the one-sided assertion.

## Bounding the change of argument across a horizontal segment

Choose a fixed $M$ so large that all zeros are strictly between $-M$ and $M$, the first residue dominates the sum of the others by a factor of two on the left edge, and the [fixed saddle asymptotic](CHERNOFF-ZEROS.md#the-saddle-side) applies at large heights on the right. For a height $T$ containing no zero put
```math
d=\sqrt{\log T}/T.
```
We bound the net change of argument of $A(s+iT)$ as $s$ traverses $[-M,M]$.

We use an elementary disk estimate. For analytic $g$ on a disk centered at a real $c$ with $g(c)\ne0$, rotate it by a constant phase so the center value is positive. The analytic function $(g(w)+\overline{g(\bar w)})/2$ after rotation has that same value at $c$, and equals the real part on the real segment. Jensen's formula therefore bounds its zero count in radius $r_0$ by
$\log(\sup |g|/|g(c)|)/\log(r_1/r_0)$ using outer radius $r_1>r_0$. On a real segment inside the smaller disk free of zeros of $g$, the absolute net change of argument of $g$ is at most $\pi$ times one plus this count. Between crossings the image stays in a half-plane.

* On $[-M,-d]$ take $g(w)=A(w+iT)$, center $-M$ and radii $M-d$, $M-d/2$. The center modulus is bounded below by first-term dominance. On the larger disk the [residue series](CHERNOFF-ZEROS.md#the-residue-side) bounds the modulus by $O(d^{-2})$, using $a_j\gg j^{2/3}$ and bounded reciprocal derivatives. Hence the change is $O(\log(1/d)/d)$.
* On $[-d,d]$ use the same function centered at $d$ and radii $2d,3d$. Its center modulus exceeds one by (1). On the larger disk the log modulus is $O(dT^2+\log T)$ from above. To see this apply the maximum principle in the strip $-3d\le\operatorname{Re}x\le M$ to $A(x)\exp((x+3d)^3/3)$. On the left edge its modulus is $O(d^{-2})$ by the series. On the right edge the fixed saddle estimate gives $O_M((1+|y|)e^{-3dy^2})$ for $y=\operatorname{Im}x$, with bounded heights absorbed in the constant. The strip bound $O_M(d^{-2})$ follows by first multiplying by $e^{-\epsilon x^4}$, exhausting by rectangles using the global order-three growth bound, then taking $\epsilon\downarrow0$. Undoing the cubic factor on the disk gives the asserted upper bound. The disk estimate now gives change $O_M(dT^2+\log T)$.
* On $[d,M]$ formula (1) applies uniformly. The phase of $-x^3/3$ in the exponential contributes a change of magnitude at most $M^2T$, and the linear and relative error factors contribute $O(1)$.

Together these give $O_M(T\sqrt{\log T})$ on the top edge of the rectangle.

## Completing the count

On the right vertical edge traversed upwards from zero to $T$, the phase change is $T^3/3-M^2T+O_M(1)$ by the fixed saddle asymptotic. On the left edge the first exponential gives change $O_M(T)$ and the remaining relative factor has bounded argument. The bottom edge is fixed and zero-free. Dividing the total phase change by $2\pi$ gives the result for $A$. At heights containing zeros take limits from above, using the uniform estimates.

Finally $D(q)$ has zeros at $q=-2^{2/3}x$ for zeros $x$ of $A$. Conjugation preserves the counts under the reversal of upper and lower halves. Thus $H_D(T)=H_A(2^{-2/3}T)$, $H_P(T)=H_D(T/2)$ and $H_p(T)=2H_D(2T)$, proving the table.

The same error gives a disk count $N_f(R)=2c_f R^3+O(R\sqrt{\log R})$. Indeed the strip bound sandwiches half the disk count between heights $\sqrt{R^2-M_f^2}$ and $R$ for a fixed strip half-width $M_f$. The difference of the leading terms is only $O(R)$.

## Concentration inside each height interval

The following quantitative version uses only the residue series and (1). For $0<\eta<1/2$, the number of zeros of $A$ with $\operatorname{Re}x\le-\eta$ in any unit height interval is
```math
O\big(\eta^{-1}\log(2/\eta)\big).
```
Indeed $A$ is bounded by $C\eta^{-2}$ on $\operatorname{Re}x<-\eta/2$. Take $x_0=-M+iy$ at the midpoint height of the interval. Map this half-plane to the unit disk by $w=(x-x_0)/(x+\eta+\overline{x_0})$, sending $x_0$ to zero. At the zeros in question, writing $a=\operatorname{Re}x\in[-M,-\eta]$, we have
```math
1-|w|^2=\frac{(2a+\eta)(-2M+\eta)}{|x+\eta+\overline{x_0}|^2}\ge c_M\eta.
```
Jensen's formula on the disk gives the bound, since the center value is uniformly bounded below. The estimate scales to $P,D,p$ with the corresponding reversal or reflection, splitting a fixed length into finitely many unit intervals when needed.

In particular for any of the four functions, at heights in $(T,T+1]$ all but $O(T^2/\log T)$ zeros lie within horizontal distance $(\log T)^2/T^2$ of the imaginary axis. On the saddle side this follows directly from (1), and on the residue side it follows by choosing this distance for $\eta$ up to a fixed scaling. The unit interval contains asymptotically $3c_f T^2$ zeros. Thus the exceptional proportion tends to zero even when both the height interval is fixed and the strip is shrinking.
