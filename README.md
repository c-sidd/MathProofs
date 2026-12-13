# MathProofs

Counterexamples, proofs and reproducible searches in combinatorics, number theory and probability.

[![Searles verification](https://github.com/farilyaz/MathProofs/actions/workflows/verify-searles.yml/badge.svg?branch=main)](https://github.com/farilyaz/MathProofs/actions/workflows/verify-searles.yml)
[![Erdős 1100 verification](https://github.com/farilyaz/MathProofs/actions/workflows/verify-erdos-1100.yml/badge.svg?branch=main)](https://github.com/farilyaz/MathProofs/actions/workflows/verify-erdos-1100.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

[Solved!](#solved) · [Research drafts](#research-drafts) · [Open questions](#open-questions) · [Verification](#verify-a-result) · [Proof guide](catalog/PROOF_GUIDE.md)

## Solved!

### Counterexamples

| Problem | What the example shows |
| :--- | :--- |
| **[Searles’ Fibonacci conjecture](conjectures/searles-counterexample/README.md)** | The weights **35, 73, 96, 143, 192, 402, 420, 804** give 256 distinct subset sums, **35 flippable pairs** and **35 chamber facets**. The conjecture predicted a maximum of **34** for each. |
| [Permutation-pattern intervals](conjectures/permutation-interval-unimodality/SEARCH_REPORT.md#replay-and-smaller-counterexample) | A smaller example with top length **372** breaks rank-unimodality. At ranks 22–24 the counts dip from 4,779,709 to 4,778,890, then rise to 4,786,406. |
| [Skew Schur interlacing](conjectures/skew-schur-ehrhart/WIDE_RUNS.md#consecutive-widths-can-fail-to-interlace) | With **nine letters**, two consecutive widths give degree-15 polynomials with all real roots, yet the roots fail to alternate. |

### Exact results and special cases

| Problem | What is proved |
| :--- | :--- |
| [Searles’ first failure](conjectures/searles-counterexample/SEVEN.md) | Both seven-atom maxima are **21**. Eight atoms give the first failure. Every eight-atom integer counterexample needs a weight of [at least **100**](conjectures/searles-counterexample/MINIMUM.md), and 100 suffices. |
| [Erdős #1100](conjectures/erdos-1100/README.md) | For squarefree integers with one through seven prime factors, the maximum counts of coprime consecutive divisor pairs are **1, 2, 4, 7, 13, 22, 38**. |
| [Morse-link periodicity](conjectures/morse-link-valuations/THREE_ADIC_PERIODS.md) | The shortest eventual period and its exact starting index are determined modulo **every power of three**. |
| [Skew Schur real-rootedness](conjectures/skew-schur-ehrhart/README.md) | Every eligible skew shape over **at most three letters** has a real-rooted Ehrhart numerator. |
| [Set partitions](conjectures/set-partition-polynomials/CUBIC_REPORT.md) | The polynomial counting blocks of size at least $j$ has only real roots for $j\ge4$ and $n<4j$. |
| [Long-cycle excedances](conjectures/long-cycle-excedances/REPORT.md) | For minimum cycle length $k\ge3$, real-rootedness and consecutive interleaving hold within the single-cycle range $k\le n<2k$. |
| [Semiorder deletion](conjectures/semiorder-deletion/README.md) | If deletion leaves width at most two, every convex mixture of the two descent polynomials has only real roots. |

**Independent checks.** [Gao–Gu 4.12](conjectures/gao-gu-4-12/README.md) and [4.13](conjectures/morse-link-valuations/PRIOR_ART.md) reproduce known counterexamples. The Erdős–Selfridge Lean work covers [448 witness rows through 100,000](https://github.com/1337isnot1337/solved-conjectures/pull/1267) and a [conditional step beyond that range](https://github.com/1337isnot1337/solved-conjectures/pull/1289).

## Research drafts

These arguments are open for independent review.

- **[Parking functions](catalog/PROOF_GUIDE.md#parking-functions-and-airy-zeros)** — With $m$ cars and $2m-1$ spaces, all roots of the excedance polynomial are real for $m\ge2$. Remove one space and the predicted fraction of nonreal roots tends to **62.1%**.
- **[Airy zeros and the Bergman process](conjectures/parking-function-excedances/BERGMAN-LIMIT.md)** — The draft derives a random limiting pattern from a fixed function by sampling the observation height. A [separate computation](conjectures/parking-function-excedances/BERGMAN-CHECK.md) bounds the probability of an empty disk over one finite height interval.

## Open questions

| Question | Progress |
| :--- | :--- |
| [Erdős #677](conjectures/erdos-677/README.md) | Ruled out equal LCMs for **3.2 million** choices of length and earlier start. |
| [Gao–Gu 4.14](conjectures/morse-link-valuations/THREE_ADIC.md) | Computed **2,049 ternary digits** of the proposed parameter. |
| [Composition ideals](conjectures/composition-ideal-unimodality/SEARCH_REPORT.md) | Found no rank dip in two grids of **87,480** hosts each and 12,000 samples. |
| [Balanced binary arrays](conjectures/balanced-binary-arrays/README.md) | Checked four columns with row cap two through **186 rows**. A [direct enumerator](conjectures/balanced-binary-arrays/verify_small_arrays.py) cross-checks 56 small cases. |
| [General skew Schur real-rootedness](conjectures/skew-schur-ehrhart/SEARCH_EXTENSIONS.md) | The [search log](conjectures/skew-schur-ehrhart/prime-alphabet-checkpoint.json) records tests on larger alphabets. |

[Browse open issues](https://github.com/farilyaz/MathProofs/issues) · [Good first issues](https://github.com/farilyaz/MathProofs/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) · [Research queue](catalog/RESEARCH_QUEUE.md) · [Problem catalog](catalog/)

## Verify a result

Run the **Searles counterexample** check with Python 3.10 or newer. It uses only the standard library.

```sh
git clone https://github.com/farilyaz/MathProofs.git
cd MathProofs
python3 conjectures/searles-counterexample/verify.py
```

```text
256 distinct subset sums, 35 flippable pairs, 35 distinct representable flips.
The eight-weight chamber has 35 facets. F_9 = 34.
```

<details>
<summary><strong>Recheck the seven- and eight-atom certificates in Lean 4</strong></summary>

With [Elan](https://github.com/leanprover/elan) and the [pinned Lean toolchain](lean-toolchain), recheck the finite certificates from the repository root.

```sh
lake build
lake env leanchecker SearlesCertificate
lake env leanchecker SearlesSeven
```

Lean checks the subset orders, flips and wall witnesses. The [geometric argument](conjectures/searles-counterexample/README.md#integer-replay) explains how the walls give facets. Separate exhaustive searches establish the seven-atom upper bound and the minimum integer weight cap.

</details>

For other results, the [proof guide](catalog/PROOF_GUIDE.md) links to the supporting arguments, data and replay instructions.

---

Maintained by [Ilyas](https://github.com/farilyaz). [Citation](CITATION.cff) · [MIT license](LICENSE) · [Upstream work](RESEARCH_STATUS.md)
