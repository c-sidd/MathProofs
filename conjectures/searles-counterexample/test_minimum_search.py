"""Compare small C++ searches with literal combinations and translated flips.

Run: python3 -B test_minimum_search.py
Set CXX to a C++20 compiler command if it is not c++.
"""

from collections import Counter
from itertools import combinations
import os
from pathlib import Path
import re
import shlex
import subprocess
import tempfile
import unittest


def direct_score(weights):
    size = 1 << len(weights)
    sums = [sum(w for i, w in enumerate(weights) if mask & (1 << i))
            for mask in range(size)]
    if len(set(sums)) != size:
        return None
    order = sorted(range(size), key=sums.__getitem__)
    edges = set(zip(order, order[1:]))
    return sum(
        not a & b and all((a | c, b | c) in edges
                          for c in range(size) if not c & (a | b))
        for a, b in edges
    )


def direct_summary(dimension, cap, total=False):
    scores = Counter()
    for weights in combinations(range(1, cap + 1), dimension):
        if total and sum(weights) > cap:
            continue
        score = direct_score(weights)
        if score is not None:
            scores[score] += 1
    a, b = 0, 1
    for _ in range(dimension + 1):
        a, b = b, a + b
    return sum(scores.values()), max(scores, default=0), sum(
        count for score, count in scores.items() if score > a
    )


class MinimumSearchTest(unittest.TestCase):
    def test_strict_and_colliding_controls(self):
        self.assertIsNone(direct_score((1, 2, 3)))
        self.assertEqual(direct_score((1, 2, 4)), 3)

    def test_cpp_against_direct_enumeration(self):
        source = Path(__file__).with_name('verify_minimum.cpp')
        compiler = shlex.split(os.environ.get('CXX', 'c++'))
        with tempfile.TemporaryDirectory() as folder:
            for dimension in (3, 4):
                binary = Path(folder) / f'minimum-{dimension}{".exe" if os.name == "nt" else ""}'
                subprocess.run([*compiler, '-O2', '-std=c++20',
                                f'-DSEARLES_DIMENSION={dimension}', str(source), '-o', str(binary)],
                               check=True)
                for cap, total in ((5, False), (8, False), (12, False), (16, True), (20, True)):
                    with self.subTest(dimension=dimension, cap=cap, total=total):
                        args = ['--total', str(cap)] if total else [str(cap)]
                        output = subprocess.run([str(binary), *args], check=True,
                                                text=True, capture_output=True).stdout
                        match = re.search(r'vectors (\d+) maximum (\d+) counterexamples (\d+)', output)
                        self.assertIsNotNone(match, output)
                        actual = tuple(map(int, match.groups()))
                        self.assertEqual(actual, direct_summary(dimension, cap, total))
                        print(f'{dimension=} {cap=} {total=}: {actual}')


if __name__ == '__main__':
    unittest.main()
