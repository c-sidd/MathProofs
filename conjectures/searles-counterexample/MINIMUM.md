# Minimum integer weights for eight-atom Searles counterexamples

Among strictly representable orders on eight atoms with positive integer weights, the least possible largest weight that violates either Fibonacci bound is **100**. Up to permutation, exactly one weight vector with largest entry at most 100 violates either bound:

```text
6 12 24 33 48 96 98 100
```

It has 256 distinct subset sums, 35 flippable pairs, and 35 chamber facets. Both counts exceed the predicted value of 34. The [Python certificate](verify_compact.py) checks all [35 subset-order flips](minimum-witnesses.csv). The [Lean certificate](SearlesCertificate.lean) checks the same finite data, including a positive point on every wall, in the namespace `Searles.Weight100`. The [facet argument](README.md#integer-replay) applies to these witnesses as well.

## Exhaustive integer search

The search needs only increasing vectors because relabelling preserves the two counts, and equal weights cause a tie. Suppose a prefix has the set of subset sums $S$. Appending a weight $w$ gives the two sets $S$ and $S+w$. A prefix with a tie cannot yield a vector with distinct subset sums, so the search retains precisely the prefixes for which the two sets are disjoint. It also discards a prefix if the sum after appending the largest admissible remaining weights would be below 255. A strict order on 256 subsets needs at least 256 distinct integers between zero and the total weight. All subset sums fit in the bitset because there are eight weights capped at 100 in this replay.

For each completed vector, the search sorts all subsets by weight. For every adjacent pair it cancels their common atoms, recording the resulting oriented disjoint pair $(A,B)$. The pair is flippable exactly when its multiplicity is $2^{8-|A\cup B|}$, since this is the number of possible common translates and each is counted at most once.

The search visits **56,911** strictly representable vectors with largest weight at most 100, and the displayed vector is the only one with more than 34 flippable pairs. Proposition 1 and Corollary 1 of the [original paper](https://arxiv.org/abs/1103.3938) bound each chamber's facet count by its flippable-pair count. Indeed the possible boundary facet is accounted for by the flippable empty-set/smallest-atom pair, which cannot have a representable flip with positive weights. This excludes both kinds of counterexample below 100 and gives uniqueness up to relabelling. The unrestricted eight-atom maxima and the smallest dimension of a counterexample remain open here.

## Minimum total weight

The smallest possible **sum** of the eight positive integer weights in a counterexample is **355**. The only vector with sum at most 355 that violates either bound, up to permutation, is the [second compact witness](COMPACT.md).

```text
6 12 16 24 32 64 67 134
```

For the total-weight search, if the current prefix has sum $T$ and $r$ weights remain, the smallest feasible completion starting at $w$ has total $T+rw+r(r-1)/2$. The checker uses this to stop each loop beyond the total cap. The tie and adjacency tests are the same as in the largest-weight search. Of the **1,148,957** vectors retained through total 355, only the displayed vector has more than 34 flippable pairs. Its 35 representable flips certify that it also attains the minimum total for a facet counterexample.

## Replay

From the repository root, use a C++20 compiler for the exhaustive search. Each exhaustive run can take several minutes.

```sh
c++ -O3 -std=c++20 conjectures/searles-counterexample/verify_minimum.cpp -o /tmp/searles-minimum
/tmp/searles-minimum 100
/tmp/searles-minimum --total 355
python3 conjectures/searles-counterexample/verify_compact.py
```

The two C++ runs print these summary lines.

```text
cap 100 first 1-93 vectors 56911 maximum 35 counterexamples 1
total cap 355 first 1-40 vectors 1148957 maximum 35 counterexamples 1
```

To distribute either replay, add an inclusive range for the first weight. Disjoint ranges covering 1 through 93 partition the largest-weight search, and ranges covering 1 through 40 partition the total-weight search. The C++ enumeration establishes both minimality results. Lean checks the weight-100 witness and its walls, and Python checks the total-355 witness and its flips.

## Fast small-search regression

From this directory, run `python3 -B test_minimum_search.py` with a C++20 compiler
available as `c++` (or set `CXX`, for example `CXX='clang++'`). The test builds
three- and four-atom versions of the same optimized search using the test-only
`SEARLES_DIMENSION` compile definition. Without that definition the eight-atom
search and its Fibonacci bound 34 are unchanged.

A separate Python enumerator lists every increasing positive vector directly,
rejects repeated subset sums, and tests all common translates of adjacent disjoint
pairs. It compares vector count, maximum flip count and counterexample count for
largest-weight caps 5, 8, 12 and total-weight caps 16, 20. Controls include the tied
vector `(1,2,3)` and strict vector `(1,2,4)`. The Fibonacci comparison follows the
chosen dimension rather than hardcoding the eight-atom threshold in test builds.

All ten searches and both controls passed with Python 3.14.6 and Zig 0.13.0's
C++20 compiler on Windows. The compile-inclusive run took 85 seconds with a cold
compiler cache. These tests check the small enumerations and pruning; they do not
replace the exhaustive eight-atom minimality certificates above.
