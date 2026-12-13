"""Enumerate small parking functions. Run: python3 -B test_preference_words.py."""

from itertools import product
from math import comb
import unittest

from verify_root_counts import marked_rows, worpitzky_rows


def direct_row(n):
    counts = [0] * n
    for word in product(range(1, n + 1), repeat=n):
        if all(value <= position for position, value in enumerate(sorted(word), 1)):
            excedances = sum(value > position for position, value in enumerate(word, 1))
            counts[excedances] += 1
    return counts


class PreferenceWordsTest(unittest.TestCase):
    def test_coefficients_through_six(self):
        choose = [[comb(n, k) for k in range(n + 1)] for n in range(8)]
        marked = list(marked_rows(6, choose))
        worpitzky = list(worpitzky_rows(6, choose))
        first_rows = ([1], [2, 1], [6, 9, 1])
        for n in range(1, 7):
            with self.subTest(n=n):
                row = direct_row(n)
                self.assertEqual(row, marked[n - 1])
                self.assertEqual(row, worpitzky[n - 1])
                self.assertEqual(sum(row), (n + 1)**(n - 1))
                if n <= 3:
                    self.assertEqual(row, first_rows[n - 1])


if __name__ == '__main__':
    unittest.main()
