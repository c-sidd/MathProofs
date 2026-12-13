# Exact periods of the Morse-link numbers modulo powers of three

Let $L_n$ be the weighted Dyck-path count of semilength $n$ with up-step weight $(2h+1)^2$ from height $h$. For $r\ge1$, the least eventual period $P_r$ and the smallest starting index $N_r$ for periodicity satisfy
$$
(P_r,N_r)=
\begin{cases}
(1,0), & r=1,2,\\[2pt]
\left(2\cdot3^{r-3},\max\{1,\lceil(r-4)/2\rceil\}\right), & r\ge3.
\end{cases}
$$
The pure-periodicity assertion, interpreted even from $n=1$, fails already at $r=7$. In fact $L_1\equiv1$ and $L_{163}\equiv730\pmod{2187}$, although $163-1=2\cdot3^4$.

Postnikov conjectured the period $2\cdot3^{r-3}$ for $r\ge3$. Gao and Gu explicitly state the pure-periodicity interpretation and prove an eventual period dividing that length. The proof here gives minimality of the eventual period and its exact starting index. Vidvuds publicly posted the same least eventual period and the same counterexample to pure periodicity before our recorded GitHub push of this proof. The [priority audit](PRIOR_ART.md) compares those results with the general formula for the first periodic index proved here. [Postnikov, Conjecture 4.3(1)](https://math.mit.edu/~apost/papers/morse-brief.pdf#page=7) · [Gao and Gu, Conjecture 4.7 and Theorem 4.8](https://arxiv.org/pdf/1908.03914#page=21)

## Stable subsequences

Use the [symmetric transfer and projection](THREE_ADIC.md#a-3-adic-limit-of-the-counts). In particular, at each finite precision $S_n=(T^{2n}P)_{00}$ represents the stable limit, $W=T^4$, and $(W-I)P$ is divisible by three. The two parity functions have expansions
$$
S_{a+2k}=\sum_{j\ge0}D_{a,j}\binom{k}{j},\qquad
D_{a,j}=(T^{2a}(W-I)^jP)_{00},\qquad a\in\{0,1\}.
$$
This identity holds by the binomial theorem for integer $k\ge0$, and extends continuously to $k\in\mathbb Z_3$, since $v_3(D_{a,j})\ge j$. Coefficients at different precisions agree because each is a finite difference of the same sequence $S_n$.

The finite differences modulo $3^7$ are

| $a$ | $D_{a,0}$ | $D_{a,1}$ | $D_{a,2}$ | $D_{a,3}$ | $D_{a,4}$ | $D_{a,5}$ | $D_{a,6}$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1846 | 351 | 2106 | 1944 | 1458 | 0 | 0 |
| 1 | 730 | 1782 | 1296 | 1701 | 729 | 0 | 0 |

Passing to falling factorials divides the term of degree $j$ by $j!$. For $j\ge7$, $j-v_3(j!)\ge5$ and this lower bound tends to infinity. Indeed $v_3(j!)\le(j-1)/2$, with $j=7,8$ checked directly by $v_3(7!)=v_3(8!)=2$. The finite table supplies the sharper divisibilities in the lower degrees.

For the even subsequence, after subtracting $S_0$ and dividing by $27$, the resulting integral power series is $k$ modulo three, coefficient by coefficient. The linear coefficient comes from $351/27\equiv1\pmod3$. The coefficients from all terms of degree $j\ge2$ are divisible by three after the normalization. For any $x\ne y$ in $\mathbb Z_3$, the difference of values of an integral power series whose coefficients tend to zero is divisible by $x-y$. Applied to the remaining terms, it yields
$$
v_3(S_{2x}-S_{2y})=3+v_3(x-y).
$$

For the odd subsequence, $(S_{2k+1}-S_1)/81$ is an integral power series with coefficients tending to zero. Modulo three it is
$$
g(k)=k+2k(k-1)+2k(k-1)(k-2)=2k^3+2k^2.
$$
This follows from $D_{1,1}$ through $D_{1,3}$, with the higher normalized terms divisible by three. Thus a shift by $t$ gives valuation at least $4+v_3(t)$. If $t$ is a unit, compare $k\equiv1\pmod3$ with $k+t$, since $g$ takes the value 1 there and 0 at the other two residues. If $3\mid t$, choose $k\equiv1\pmod3$ again. The Taylor expansion has leading term $t\,g'(k)$ modulo $3^{v_3(t)+1}$ for the normalized series, and $g'(k)=k$ modulo three. Hence the lower bound is attained. In particular the least period in the **subsequence index** $k$ of $S_{2k+1}\bmod3^r$ is $3^{\max(0,r-4)}$.

The parity sequences have different constant residues modulo 27, namely $10$ and $1$. For $r\ge3$, every period of $S_n\bmod3^r$ is therefore even, say $2t$. The even-subsequence isometry requires $3^{r-3}\mid t$. This condition is sufficient on both parities. For $r=1,2$, both parities have constant residue $1$.

## Exact first index of periodicity

Extend the [transient calculation](THREE_ADIC.md#exact-comparison-with-the-original-counts) to both parities. With $u=(I-P)e_0/3$ and $U=T(I-P)/3$, the values of $u^\mathsf{T}(U^2)^nu$ for $n=0,\ldots,7$ are
$$
(11,18,18,9,18,9,18,9)\pmod{27},
$$
and the full state repeats at indices 2 and 8. Thus the comparison has exact valuation
$$
v_3(L_n-S_n)=
\begin{cases}
2,&n=0,\\
2n+4,&n\ge1.
\end{cases}
$$
It follows that $L_n$ agrees with the periodic $S_n$ modulo $3^r$ from the claimed $N_r$ onward. To establish minimality, suppose $L_n\bmod3^r$ were periodic with some period $q$ from a smaller index. On the eventual tail, $q$ is a period of $S_n$, so it is a multiple of the least period of $S_n$. Shifting any index in the supposed earlier periodic part by enough copies of $q$ then forces $L_n\equiv S_n\pmod{3^r}$ at that index. This contradicts the exact transient valuation immediately before $N_r$.

These period results concern the same sequence and explain exactly when reductions to the stable limit are valid. The all-index valuation problem in Gao and Gu's separate Conjecture 4.14 still requires controlling unusually close positive-integer approximations to the root. [Remaining case for Conjecture 4.14](THREE_ADIC.md#faster-lifting-from-a-short-block-of-ordinary-counts)

## Reproduction

Run the exact verifier and Lean certificates from the repository root.

~~~sh
PYTHONDONTWRITEBYTECODE=1 python3 conjectures/morse-link-valuations/verify_periods.py
lean +leanprover/lean4:v4.19.0 conjectures/morse-link-valuations/ThreeAdicCertificate.lean
lean +leanprover/lean4:v4.19.0 conjectures/morse-link-valuations/ThreeAdicTransient.lean
lean +leanprover/lean4:v4.19.0 conjectures/morse-link-valuations/PurePeriodCounterexample.lean
~~~

The Python verifier independently scans the original modular path counts through precision nine as a sanity check. Lean checks the finite parity table and the height-truncated witness by kernel reduction. The transient cycle uses native evaluation. The pure-period counterexample also starts from an untruncated weighted-prefix recurrence in Lean and proves the correctness of the eight-height modular dynamic program, including why paths at the omitted height have zero contribution. Kernel reduction checks the residues. The counterexample theorem reports only `propext` and `Quot.sound`. The all-precision minimal-period argument is the written proof above.

## Independent height-matrix replay

From this directory, run `python3 -B check_period_matrix.py`. It constructs the
weighted height transition matrix directly and computes `(T^(2n))[0,0]` by binary
matrix exponentiation, independently of the path-sequence scan. The up-step from
height `h` has weight `(2h+1)^2`; every down-step has weight 1.

Modulo `3^r`, put `H = (3^ceil(r/2)-1)/2`. Any path that exceeds height H contains
the up-step from H, whose weight is `3^(2*ceil(r/2)) = 0 mod 3^r`. Omitting those
paths is therefore exact; heights 0 through H suffice for every index tested.

| r | Modulus | Period | Start | At start | One period later | Before start | One period later |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 27 | 2 | 1 | 1 | 1 | 1 | 10 |
| 4 | 81 | 6 | 1 | 1 | 1 | 1 | 64 |
| 5 | 243 | 18 | 1 | 1 | 1 | 1 | 145 |
| 6 | 729 | 54 | 1 | 1 | 1 | 1 | 388 |
| 7 | 2187 | 162 | 2 | 10 | 10 | 1 | 730 |
| 8 | 6561 | 486 | 2 | 10 | 10 | 1 | 5104 |

The script also explicitly checks `L_1 = 1` and `L_163 = 730` modulo 2187.
The preceding mismatch rules out starting the stated period one index earlier.
Agreement at the displayed boundary alone does not prove agreement for every later
index, or minimality among all possible periods; those are established by the written
argument above. The replay passed with Python 3.14.6 using only the standard library.
