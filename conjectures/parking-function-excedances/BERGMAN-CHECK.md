# A finite-height check of the Airy zero process

For $Y$ uniform on $[12,13]$ and $N=5$, the probability that the disk
$|(z-1)/(z+1)|<1/2$ contains no zeros in the [rescaled coordinates](BERGMAN-LIMIT.md) lies in
$$
[29500/40960,29502/40960].
$$
This is a computer-assisted bound for one finite window. It uses the original transform and does not assume the asymptotic expansion in odd frequencies.

Run [certify_bergman_window.py](certify_bergman_window.py) with assertions enabled, Python, python-flint 0.9.0 and NumPy (tested with 2.5.5). Each row gives the patch index, zero count in the patch, empty subinterval count and unresolved subinterval count. The final row gives lower numerator, upper numerator and denominator. A failed assertion invalidates the run.

## Covering every height

In the original coordinate the disk has center $iY-B(N/Y)^2$ and radius $4(N/Y)^2/3$, where $B=5/3$. Divide the unit interval into 40 equal patches. At each midpoint $m$ set $s=(N/m)^2$ and $x=im+s(w-B)$. In $w$ the center and radius are
$$
B(1-(m/Y)^2)+i(Y-m)/s,\qquad 4(m/Y)^2/3.
$$
For any two heights in the patch separated by at most $h$, the center displacement plus the absolute radius change is at most $h/s+9h/m$, since $2m^2/(m-1/80)^3<3/m$. The code rounds this bound up by replacing the last denominator by $m-h$. With the patch half-width this proves containment in $|w|<R=1.45$.

## Enclosing all zeros in a patch

Use the [normalized residue series and its integral tail bound](CHERNOFF-BAND.md#an-off-axis-certificate). Throughout the patch disk $-\operatorname{Re}x\ge (B-R)N^2/13^2$. On $|w|\le B$ each of the first $J=8000$ terms has modulus at most one. Cauchy's coefficient estimate bounds the error after degree $D=220$ for this finite sum by
$$
J(R/B)^{D+1}/(1-R/B).
$$
The combined residue and polynomial error $E$ is below $1.90\cdot10^{-8}$. Arb encloses the Taylor coefficients of the exact polynomial $p$ with 128-bit working precision.

Set $M=\sum_{k\ge2}k(k-1)|p_k|R^{k-2}$. Subdivide the boundary into arcs until at each start $a$ and arc length $L$,
$$
|p(a)|> E+L|p'(a)|+ML^2/2.
$$
Taylor's formula along chords puts each image arc of $p$ inside a disk avoiding zero. Its argument increment is the principal argument of the endpoint ratio. Summing and dividing by $2\pi$ isolates a unique integer winding number. The same inequality gives $|p|>E$ on the circle, so Rouché transfers the count to the normalized transform.

NumPy proposes root centers from contour power sums and Newton refinement. For each center $c$ the code checks containment of its radius $r=10^{-5}$ disk in the patch and
$$
r|p'(c)|>|p(c)|+E+Mr^2/2.
$$
Comparison with the linear term gives exactly one zero there. Disjointness and equality with the winding count prove completeness.

Finally divide each patch into 1024 equal subintervals. At each midpoint test each root center against the moving disk, allowing both the root radius and the displacement bound for a subinterval half-width. The bound counts an interval as empty only when all roots are certainly outside, and occupied only when some root is certainly inside. Two unresolved intervals contribute only to the upper bound. No sampling assumption is needed.

A second run with 192-bit precision, 48 patches, 2048 subintervals per patch, $J=9000$, $D=240$ and $R=1.44$ gave $[70801/98304,70805/98304]$. These enclosures overlap. The second run changes the numerical parameters while retaining the same proof and implementation.
