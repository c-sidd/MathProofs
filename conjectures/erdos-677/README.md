# Erdős #677

No equal LCMs found in **3,200,000 cases**. For each length and earlier start below, the exact search covered every later disjoint interval of the same length.

| Interval length | Earlier start |
| --- | --- |
| 5–8 | 1–500,000 |
| 9–16 | 1–100,000 |
| 17–24 | 1–50,000 |

[Search proof and replay](SEARCH.md)

## Small independent quotient check

From this directory, run `python3 -B test_quotient.py`. It checks all 4,000 intervals
with lengths 5 through 24 and starts 1 through 200 against the direct product divided
by the direct LCM. A failure identifies the first mismatching start and length.
This fast regression check does not run the collision search or extend its coverage.
