"""Direct product/LCM check. Run: python3 -B test_quotient.py."""

from math import lcm, prod
import unittest

from search import quotient, quotient_tables


class QuotientTest(unittest.TestCase):
    def test_all_four_thousand_intervals(self):
        checked = 0
        for length in range(5, 25):
            tables = quotient_tables(length)
            for start in range(1, 201):
                values = range(start, start + length)
                expected = prod(values) // lcm(*values)
                self.assertEqual(quotient(start, tables), expected,
                                 f'first mismatch at start={start}, length={length}')
                checked += 1
        self.assertEqual(checked, 4000)


if __name__ == '__main__':
    unittest.main()
