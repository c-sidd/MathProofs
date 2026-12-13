# Consecutive interlacing for large cutoffs in the first four degrees

26 November 2026

For $P_{n,j}(t)$ counting ordinary set partitions of $[n]$ by the number of blocks of size at least $j$, the following ranges admit the oriented consecutive interleaving in the conjecture.

- Every cutoff $j\ge2$ and every pair with $n+1<2j$.
- Every cutoff $j\ge131072$ and every pair with $n+1\le4j$. This includes the transition into degree four.
- A separate exact search checks the strip $4\le j\le100$ and $n+1\le4j$.

The analytical interleaving is strict when both polynomials are nonconstant. Constant pairs satisfy the convention vacuously. The bounds below leave the general question unresolved, especially for fixed $j\ge4$ as $n$ increases. [Author's statement and known cases](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) · [Interleaving convention](https://www.symmetricfunctions.com/realRootedInterlacing.htm)

## Shifted coefficients

Write $F_{m,k}=[x^k]P_{m,j}(1+x)/m!$, $c_r=B_r/r!$ and $q_r=c_r/c_{r-1}$. For $A_j(z)=\sum_{r\ge j}z^r/r!$ and $H(z)=j!z^{-j}A_j(z)$, the marked-block identity is

$$
F_{m,k} = \frac{[z^{m-kj}]H(z)^k\sum_{r\ge0}c_rz^r}{k!(j!)^k}.
$$

The $q_r$ are nonincreasing by normalized Bell log-concavity. In degree one, the root in the shifted variable $x$ is $-1/E_m$, where

$$E_m=F_{m,1}/F_{m,0}=\sum_{r=j}^m \frac{c_{m-r}}{r!c_m}.$$

Every term already present increases weakly from $m$ to $m+1$, by $q_{m-r+1}\ge q_{m+1}$, and a new positive term appears. The linear root moves strictly to the right. A constant followed by a linear polynomial also interleaves. This proves the first range. [Normalized Bell log-concavity, Lemma 2](https://arxiv.org/pdf/math/0104137)

## A root interval lemma

Let $f(x)=\sum_{k=0}^d a_k x^k$ have positive coefficients. Set $r_k=a_{k-1}/a_k$. Suppose $r_{k+1}/r_k\ge Q$ for all relevant $k$, and choose $0<\delta<1/2$ with $Q>32/\delta$. Then the magnitude of the $k$-th negative root, in increasing order of magnitude, lies strictly between $(1-\delta)r_k$ and $(1+\delta)r_k$.

At $x=-u$ with $u=(1\pm\delta)r_k$, measure all term magnitudes relative to term $k-1$. The two terms indexed $k-1,k$ have opposite signs with combined magnitude $\delta$. The left tail has consecutive outward ratios at most $2/Q$, including its first ratio from term $k-1$. The right tail has the same bound starting from term $k$, whose relative magnitude is less than 2. The combined tails have magnitude at most $12/Q<\delta$, by summing geometric series. So the two endpoint signs are opposite. The $d$ intervals are disjoint since $Q>(1+\delta)/(1-\delta)$, and the degree is $d$. The proof includes degree one with empty tails.

## Bounds for consecutive rows

Set $T=n+1\le4j$, with $j\ge131072$. We can suppose $n\ge j$, since the remaining pairs are constant or make the transition to degree one. Use $L=1+\log(4j)$, $h=1/((j+1)q_T)$, and $\delta=1/(128L)$. The Bell ratio estimate gives $q_T\ge1/(2\log T)$, so $h<2L/j<1/2$. The elementary bounds used below are

$$
32 L(4+12L)<j,\quad 32L^2<j,\quad
16L/j<\log 2,\quad 4096L<4ej .
$$

They hold at $j=131072$, using $2<L<15$ there, $e>8/3$ and $\log 2>1/2$. They continue to hold because $L/j$ and $L^2/j$ decrease for $L>2$. [Grunwald and Serafin, Theorem 5.2](https://arxiv.org/html/2408.14182v1#S5)

For $m=n,T$, every interior coefficient quotient $F_{m,k}^2/(F_{m,k-1}F_{m,k+1})$ exceeds $4096L$. To see this, use inequality (1) and the product argument from the cubic report with $N=m-(k-1)j$. For the last $j-\lfloor3j/4\rfloor$ factors of $R_N(j)$, each log ratio is less than $4/j-j/(mL)\le4/j-1/(4L)<0$. The other log ratios are nonpositive. Hence $R_N(j)<\exp(1-j/(16L))$. The coefficient correction satisfies $(1-h_m)^{2k}>e^{-1}$ since $h_m=1/((j+1)q_m)\le h$, $k\le4$, and $4kh\le32L/j<1$. The lower bound on the quotient is therefore greater than $\exp(j/(16L)-2)>4096L$. The last step uses $j/(16L)>2L$ and $\log(4096L)<L$. [Marked-block inequality and Bell product argument](CUBIC_REPORT.md)

For every root index $k$ present in both rows, let $r_k(m)=F_{m,k-1}/F_{m,k}$. We next prove

$$\exp(1/(32L))<r_k(n)/r_k(T)<4L.\tag{1}$$

Write $a=T-kj\ge1$ and $b=a+j\le T$. The convolution formula bounds the growth of $F_{n,k}$ from below by $q_a$. Every existing term grows by a ratio $q_{a-s}\ge q_a$, and any new term is nonnegative. The upper bound is $q_a(1-h)^{-k}$ by applying the marked-block upper bound at $T$ and the lowest-size term at $n$. For $k-1$, the growth bounds are $q_b$ and $q_b(1-h)^{-(k-1)}$. It follows that the ratio in (1) lies between $(q_a/q_b)(1-h)^{k-1}$ and $(q_a/q_b)(1-h)^{-k}$.

For the lower bound, replace $a$ by $a'=\max(a,\lfloor3j/4\rfloor+1)$, which only decreases $q_a$. Then $b-a'\ge j/4$ and $a'>3j/4$. Integrating the logarithmic derivative of $W$ as in the cubic proof gives $\log(W(b)/W(a'))\ge j/(4TL)\ge1/(16L)$. The two Bell ratio errors cost less than $4/j$. The additional factor $(1-h)^{k-1}$ costs at most $2(k-1)h<12L/j$ in the log. The first elementary bound above therefore proves the lower inequality in (1). For the upper bound use $q_a\le q_1=1$, $q_b\ge q_T\ge1/(2\log T)$, and $(1-h)^{-k}\le e^{2kh}<2$. These prove the upper inequality in (1).

## Comparing root positions

The root interval lemma applies in both rows with $Q=4096L=32/\delta$. For common index $k$, (1) puts the later root at strictly smaller magnitude, since $\log((1+\delta)/(1-\delta))\le3\delta<1/(32L)$. Whenever the later row also has root $k+1$, its ratio $r_{k+1}(T)$ exceeds $4096Lr_k(T)$, while $r_k(n)<4Lr_k(T)$. Even after expanding both root intervals, the later root $k+1$ has strictly larger magnitude than earlier root $k$. Thus in increasing order of magnitude the roots alternate later, earlier, later, earlier, with one extra later root at the end if the degree increases. Reversing these lists to order the negative roots from left to right gives exactly the conjectured orientation. Translation from $x$ to $t$ preserves this order.

## Extension to any fixed degree bound

More generally, take any integer $D\ge2$ and $L=1+\log(Dj)$. The same root comparison proves consecutive interleaving for all $n+1\le Dj$ if $j\ge1024$ and

$$
j>8DL(4+4DL),\qquad
j>4DL(2+\log(1024DL)).
$$

Here are the constants for replaying the argument. Choose $\delta=1/(32DL)$ and $Q=1024DL$. The log of the coefficient correction $(1-h_m)^{2k}$ is greater than $-8DL/j>-1$. The estimate for the Bell product becomes $\log R_N(j)<1-j/(4DL)$. The coefficient quotients therefore exceed $\exp(j/(4DL)-2)>Q$. For growth across the two rows, the comparison from $a'$ to $b$ gives a log gap at least $1/(4DL)$, with Bell estimation error less than $4/j$ and coefficient correction at most $4DL/j$. The first hypothesis gives $\log(r_k(n)/r_k(T))>1/(8DL)>3\delta$. The upper bound $4L$ still holds since $(1-h)^{-k}\le \exp(4DL/j)<2$. The same two interval comparisons apply because $Q>4L(1+\delta)/(1-\delta)$. For each fixed $D$, both lower bounds on $j$ are eventually satisfied. They also allow growing degrees, for example by choosing $D=\lfloor j^{1/4}\rfloor$ for all sufficiently large $j$.

## Finite verification

The additional computation compares the two existing exact coefficient recurrences, then checks positive definiteness of each consecutive pair's Bézout matrix by exact integer elimination. The certificate and its orientation are described in the original mathematical specification. Reproduce the strip check from this directory with `.venv/bin/python verify_interlacing_strip.py`. [Certificate specification](THEORY.md) · [Verifier](verify_interlacing_strip.py) · [Results](results/interlacing_strip.json)

All 20,176 pairs passed. The check took 6.19 seconds wall time and 5.85 CPU seconds on one of eight logical cores. The analytic ranges above do not depend on the computation.

### Optional cutoffs 101 through 110

The verifier now accepts a cutoff range and a separate result path. From this directory:

```sh
python3 -B verify_interlacing_strip.py --first-cutoff 101 --last-cutoff 110 --output results/interlacing_strip_101_110.json
```

All **4,220** additional consecutive pairs passed both coefficient recurrences and the
exact integer Bézout leading-minor check, including the transition into degree four.
The coverage is `101 <= j <= 110` and `0 <= n < 4j`. The result records each cutoff's
last index, minimum nonempty minor and source hashes. A failed certificate reports
its first `(j,n)` and both coefficient vectors.

The run took 4.16 seconds wall time and 4.08 CPU seconds on Python 3.14.6 with SymPy
1.14.0, one worker and 16 visible logical CPUs on Windows. A local runner supplied
an empty module for the unused Unix-only `resource` import in `research.py`; none of
that module's APIs are called by this strip replay. The committed verifier remains
runnable normally on Linux. This is finite evidence, not a proof of the general conjecture.

No flags retains the original 4-through-100 range and result destination. A non-default
range requires `--output` and refuses the baseline destination, keeping the original
certificate separate. The extension result is [recorded separately](results/interlacing_strip_101_110.json).
