# Excedance roots of parking functions

For a parking function $w=(w_1,\ldots,w_n)$, let $E_n(t)$ count parking functions with a factor of $t$ for every position $i$ with $w_i>i$. Jivin Meena's length-17 counterexample refutes Alexandersson's real-rootedness conjecture. The existing Lean development verifies the length-17 coefficient row and its nonreal-root certificate. [Author's statement and attribution](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#counterexamplesParkingPeaks) · [Published proof and Lean scope](https://itsdavis.com/solved-conjectures/results/alexandersson-parking-excedance/)

The [uniform half-density dichotomy](DENSITY-DICHOTOMY.md) gives a sharp boundary for sufficiently large $m$. With $n\ge2m-1$ spaces all roots are simple and negative. With $m\le n\le2m-2$ a positive fraction of the roots stay a fixed distance from the real line, uniformly in $n$. When $m/n\to1$, the [explicit lower bound](SQUARE-FRACTION.md) gives more than $m/400$ nonreal roots for sufficiently large $m$, counted with multiplicity.

The [intermediate-scale theorem](MESOSCOPIC.md) counts $\Theta(nh^2)$ roots inside $|\log t|\le h$ when $h\to0$, $nh^2\to\infty$ and $n-m=o(nh)$. It also gives different exponential rates for upper and lower tails of the excedance count.

If the surplus $r=n-m$ grows faster than $\sqrt n$ and stays $o(n)$, the [surplus crossover theorem](SURPLUS-CROSSOVER.md) finds order $r^2/n$ nonreal roots in every window $|\log t-2r/n|\le\epsilon r/n$ for fixed $\epsilon>0$. The [zero-free region](SURPLUS-ZERO-FREE.md) places the nearest root in the log coordinate between $(\sqrt2-o(1))r/n$ and $(2+o(1))r/n$.

For $\sqrt n=o(r)$ and $r=o(n^{4/5})$, the [parabolic window](PARABOLIC-WINDOW.md) relates the limiting roots to Chernoff's distribution and gives their scale $(r/n^2)^{1/3}$ about the finite transition center. The [closest-pair certificate](CHERNOFF-NEAREST.md) gives the limiting distance constant $9.52930803828\ldots$ in these coordinates. The [complex zero count](CHERNOFF-ZEROS.md) gives the leading cubic constant and a vertical strip containing every limiting zero. The [local count](CHERNOFF-LOCAL.md) gives the number in shrinking height intervals. The [odd-frequency expansion](MICROSCOPIC.md) predicts gaps of at most order $T^{-2}$ between heights of limiting zeros and places all sufficiently high parking-limit zeros in the right half-plane. The [scaled distances](ZERO-DISTANCE-LAW.md) have a limiting distribution with infinite mean. A [Gaussian limit for reciprocal-square phases](RECIPROCAL-TAIL.md) gives the precise tail $\nu((s,\infty))\sim1/(2s)$. A [certified off-axis zero and recurrence argument](CHERNOFF-BAND.md) give a matching linear count for the exceptions to concentration near the imaginary axis.

The [critical surplus window](CRITICAL-SURPLUS.md) resolves individual roots near the finite transition center when $r=o(n)$ and $r/n^{4/5}$ tends to a positive constant or infinity. A Brownian motion with parabolic drift enters the limit at the $n^{4/5}$ scale.

At a uniformly sampled height, the [Bergman limit theorem](BERGMAN-LIMIT.md) relates groups of zeros of the reciprocal Airy transform to the determinantal process of Peres and Virág. It gives an explicit disk-avoidance probability in the rescaled coordinates.

The [asymptotic proof](ASYMPTOTIC.md) shows that the original unweighted polynomials have arbitrarily many distinct nonreal roots as the length increases. A [rational certificate for two limiting conjugate pairs](LIMIT-ZEROS.md) gives explicit locations on the square-root scale. The [zero-density theorem](ZERO-DENSITY.md) gives a logarithmic count of nonreal roots in a larger shrinking window. The [extra-spaces theorem](EXTRA-SPACES.md) extends the unbounded count to parking functions with up to order √n empty spaces, for each limiting ratio of empty spaces to √n. When the surplus grows faster than $\sqrt n$ and remains $o(n)$, the [intermediate-surplus theorem](INTERMEDIATE-SURPLUS.md) gives a Gaussian limit and excludes roots from every fixed disk on the $1/\sqrt n$ scale. The [fixed-density theorem](FIXED-DENSITY.md) proves a zero-free neighborhood of $1$ when a positive fraction of spots stays empty and locates a positive-real accumulation point of nonreal roots at sufficiently high fixed density.

The [smallest-root theorem](SMALL-ROOTS.md) gives a reciprocal-gamma limit near zero. The roots of any fixed finite rank by increasing modulus are asymptotic to $-j/n$.

For $n\ge2m-1$ and $m<n$, the [half-density theorem](HALF-DENSITY.md) gives an exact determinant, all simple negative roots, and strict interlacing as cars are added.

Removing one space gives a [limiting nonreal fraction](HALF-DENSITY-BOUNDARY.md) of about 62.1%. The [one-spot interpolation](HALF-DENSITY-PERTURBATION.md) determines how much of the weight correction is needed for the first collision and counts the nonreal roots near that threshold.

## Exact root counts

Every consecutive pair $E_{n-1},E_n$ strictly interlaces for $2\le n\le16$. The degree of $E_n$ is $n-1$. The first departure from real-rootedness is at length 17, and the number of nonreal roots increases in steps through length 144. The verifier uses integer arithmetic and checks that each row has only simple roots.

| Lengths | Nonreal roots |
| ---: | ---: |
| 1–16 | 0 |
| 17–29 | 2 |
| 30–43 | 4 |
| 44–54 | 6 |
| 55–65 | 8 |
| 66–78 | 10 |
| 79–89 | 12 |
| 90–99 | 14 |
| 100–110 | 16 |
| 111–120 | 18 |
| 121–131 | 20 |
| 132–143 | 22 |
| 144 | 24 |

## Coefficients and root certificates

The first coefficient calculation factors the published marked-position recurrence into two binomial transforms. A state with $a$ marked positions and $u$ unmarked entries counts partial objects after processing the preceding preference values. At value $j$, choose $s$ new marks among the $j-1-a$ eligible unused positions. Insert $v$ identical unmarked entries into the existing list in $\binom{u+v}{v}$ ways. The factors are independent, which allows one transform on the marked count followed by a separate transform on the length of the unmarked list. Keep states with $a+s+u+v\ge j$ to enforce the parking prefix condition. After value $n$, the state with $k$ marks and total length $n$ is the coefficient of $x^k$ in $E_n(1+x)$. A final binomial transform gives the actual coefficients.

The second calculation uses the [Worpitzky recurrence in the upstream research note](https://github.com/1337isnot1337/solved-conjectures/blob/add67fb2/research/alexandersson-parking/README.md#an-exact-recurrence-for-the-worpitzky-transform). If $q_n(m)$ is the coefficient of $t^m$ in $E_n(t)/(1-t)^{n+1}$, that recurrence is

```math
q_n(m)-q_n(m-1)=\sum_{\ell+r=n-1}(\ell+1)q_\ell(m)q_r(m-1).
```

The replay verifies equality of the full coefficient vectors from the two calculations and compares the entire length-17 row with the published certificate.

To count real roots, form the Sturm chain beginning with $E_n,E_n'$. Each next polynomial is a positive multiple of the negative rational remainder. The program keeps the steps integral by using positive pseudodivision multipliers and dividing by positive coefficient content. Sturm variations at the two infinities depend only on the degrees and leading signs. A nonzero constant at the end verifies squarefreeness, so subtracting the real-root count from the degree gives the nonreal-root count with multiplicity.

For interlacing, start the negative-remainder chain at $E_n,E_{n-1}$. Through $n=16$, the degrees drop by exactly one at every step and every leading coefficient is positive. Working backwards from the constant, the negative remainder gives alternating signs at the roots of the smaller polynomial. The intermediate value theorem and the signs at infinity give one root in each gap and one beyond each extreme root. This proves strict interlacing, including the two end gaps.

## An infinite weighted extension

For $n\ge N$, give positions $1,\dots,N-1$ weight one and positions $N,\dots,n-1$ weight $L>0$. In the weighted polynomial, each excedance contributes $t$ times its position's weight. The position $n$ can never be an excedance.

If the preference at position $n-1$ is an excedance, it must equal $n$. All other preferences are at most $n-1$ by the parking prefix condition. Deleting that position leaves a parking function of length $n-1$ with the same remaining excedances. This is the [published marked-position deletion identity](https://github.com/1337isnot1337/solved-conjectures/blob/add67fb2/research/alexandersson-parking/README.md#a-multiaffine-refinement-that-would-suffice). Iterating it shows that the coefficient of $L^{n-N}$ in the weighted polynomial is $t^{n-N}E_N(t)$.

Dividing by $L^{n-N}$ and sending $L$ to infinity gives coefficientwise convergence to that polynomial. Choose disjoint disks around its nonreal roots that avoid the real axis. Rouché's theorem preserves the number of roots in those disks for sufficiently large $L$. Taking $N=144$, for every $n\ge144$ there are positive position weights giving at least 24 nonreal roots. This statement allows the weights to depend on $n$. The unweighted counts are finite results.

## Replay

The standard-library verifier defaults to length 48. The optional GMP replay speeds up the same exact Sturm calculation. The Python and GMP versions agree through length 113. Both consume coefficient rows checked against the two recurrences and the length-17 reference.

```sh
cd conjectures/parking-function-excedances
python3 verify_root_counts.py

c++ -O3 -std=c++17 sturm_gmp.cpp $(pkg-config --cflags --libs gmpxx) -o /tmp/parking-sturm
set -o pipefail
python3 verify_root_counts.py --through 144 --coefficients | /tmp/parking-sturm
```

## Small independent coefficient check

From this directory, run `python3 -B test_preference_words.py`. It enumerates every
preference word of lengths 1 through 6, retains exactly those whose sorted entries
satisfy `a_i <= i`, and counts strict excedances on the original word. Every coefficient
is compared with both existing formulas. The first three rows are `[1]`, `[2, 1]`,
and `[6, 9, 1]`; each checked row sums to `(n + 1)^(n - 1)`.
