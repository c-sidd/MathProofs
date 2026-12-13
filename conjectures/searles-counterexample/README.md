# A counterexample to Searles’ Fibonacci conjecture

The positive integer weights

```
35, 73, 96, 143, 192, 402, 420, 804
```

give a strict representable comparative probability order on eight atoms with exactly **35 flippable pairs**. Each of the 35 flips is representable. The corresponding hyperplane-arrangement chamber has **35 facets**. Since the ninth Fibonacci number is 34, this refutes both asserted Fibonacci equalities in Searles’ conjecture.

The **smallest possible largest positive integer weight** for an eight-weight counterexample is **100**. The weights **6, 12, 24, 33, 48, 96, 98, 100** again give 35 flippable pairs and 35 facets. [Proof of minimality and exhaustive replay](MINIMUM.md) · [Two other compact witnesses](COMPACT.md)

[Sharp bounds for orders grouped by cardinality and the seven-weight search](CARDINALITY.md) · [Exact seven-atom maxima and Lean witness](SEVEN.md)

## Statement and scope

In Section 3 of [Chevyrev, Searles and Slinko, *On the Number of Facets of Polytopes Representing Comparative Probability Orders*](https://arxiv.org/abs/1103.3938), Searles’ conjecture asserts $`M(n)=m(n)=F_{n+1}`$. The paper defines $`m(n)`$ as the maximum number of flippable pairs in a representable order and $`M(n)`$ as the maximum chamber facet count. The certificate gives $`m(8)\ge 35`$ and $`M(8)\ge 35`$. It does not determine the maxima or settle whether the two functions are equal.

## Verify it yourself

The Python check takes only a moment and uses the Python 3.10+ standard library.

```sh
git clone https://github.com/farilyaz/MathProofs.git
cd MathProofs
python3 conjectures/searles-counterexample/verify.py
```

Expected output:

```text
256 distinct subset sums, 35 flippable pairs, 35 distinct representable flips.
The eight-weight chamber has 35 facets. F_9 = 34.
```

For the Lean check, install Lean via [Elan](https://github.com/leanprover/elan) and run these commands from the repository root. The version is pinned in [lean-toolchain](../../lean-toolchain).

```sh
lake build
lake env leanchecker SearlesCertificate
```

You can also inspect the [public verification runs](https://github.com/farilyaz/MathProofs/actions/workflows/verify-searles.yml).

## Integer replay

Sort the 256 subsets by their integer weight sums. The sums are all distinct. A flippable pair is an adjacent disjoint pair whose entire orbit under common disjoint translation is adjacent in the same direction. The checker enumerates each adjacent disjoint pair and tests every permitted translate. Exactly 35 pass. For example, the subset containing weights 35, 73, 96, and 192 sums to 396 and immediately precedes the singleton of weight 402. Each of the eight common translates using the remaining weights 143, 420, and 804 is also consecutive. See the [worked mask-to-wall example](#worked-wall-example-396-versus-402) below.

The [witness table](witnesses.csv) gives positive integer weights for each flipped order. The mask columns use bit zero for the first weight. For each row, the checker swaps the adjacent endpoints of every translated pair and independently sorts all subset sums for the proposed new weight vector. The lists agree exactly, there are no ties, and the 35 flipped orders are distinct. The certificate uses only integer arithmetic and the Python standard library. No numerical solver is needed to replay it.

For each flip, the original and new weight vectors lie strictly on the same side of every comparison hyperplane except the one defined by that pair. All swapped comparisons produce that same hyperplane because common weights cancel. In the positive simplex, the segment between the normalized vectors crosses this hyperplane with every other comparison still strict. It therefore crosses a facet. These facets are distinct, since the ordered disjoint pairs have distinct primitive signed vectors. Proposition 1 of the paper gives the chamber's exact facet count from the friendly flip count. Its possible extra boundary facet would require the pair consisting of the empty set and the first atom to be flippable, and the checker rules out that pair.

## Lean certificate

[SearlesCertificate.lean](SearlesCertificate.lean) checks the positive weights, the strict order of all 256 subsets, the exact flippable-pair count, all 35 distinct flipped orders, and the absence of the possible extra boundary pair. It also checks a positive point on each of the 35 walls. At each wall, precisely the designated translated adjacent comparisons become equal. Lean's kernel performs these finite checks for both the original vector and the weight-100 vector. The geometric passage from those checks to facets is the argument above.

## Discovery and credit

The example arose from a search over six-weight circular residue orders, followed by lifting a residue pattern to an ordinary subset-sum order with two binary weights. The exact certificates replay the result independently of the search. See the [original conjecture](https://arxiv.org/abs/1103.3938).

## Worked wall example: 396 versus 402

Bit zero corresponds to weight 35. Thus masks **23** (`1+2+4+16`) and **32**
select `(35,73,96,192)` and `(402)`. Their original gap is `402-396=6`.
The first row of [witnesses.csv](witnesses.csv) gives the flipped weights
`(16,32,42,62,84,173,182,348)`: the same sums are 174 and 173, so the reversed gap is 1.

The unused weights 143, 420 and 804 have bits 8, 64 and 128. Their eight common
translates remain consecutive:

| Common mask | Left mask | Right mask | Original sums | Reversed sums | Equal wall sum |
| ---: | ---: | ---: | --- | --- | ---: |
| 0 | 23 | 32 | 396, 402 | 174, 173 | 1440 |
| 8 | 31 | 40 | 539, 545 | 236, 235 | 1955 |
| 64 | 87 | 96 | 816, 822 | 356, 355 | 2952 |
| 72 | 95 | 104 | 959, 965 | 418, 417 | 3467 |
| 128 | 151 | 160 | 1200, 1206 | 522, 521 | 4332 |
| 136 | 159 | 168 | 1343, 1349 | 584, 583 | 4847 |
| 192 | 215 | 224 | 1620, 1626 | 704, 703 | 5844 |
| 200 | 223 | 232 | 1763, 1769 | 766, 765 | 6359 |

[`wallWeightsFor`](SearlesCertificate.lean) takes `reversedGap * base + originalGap * flipped`.
Here that is `base + 6*flipped`, giving `(131,265,348,515,696,1440,1512,2892)`.
The new right-minus-left gap is `1*6 + 6*(-1) = 0`; any common translate adds the
same weight to both sides. This explains the equalities in the table. The finite
wall check and the geometric passage to facets are described above.

Replay every displayed sum, gap, mask and original adjacency from this directory:

```sh
python3 -B replay_wall_example.py
```
