"""Literal Dyck-path cross-check. Run: python3 -B test_dyck_paths.py."""

from math import comb
import unittest

from replay import by_first_return, weighted_catalan


def path_weights(n):
    """Yield the k=2 weight of every nonnegative path with n up/down steps."""
    def visit(up, down, height, weight):
        if up == down == n:
            yield weight
            return
        if up < n:
            yield from visit(up + 1, down, height + 1, weight * (2 * height + 1)**4)
        if down < up:
            yield from visit(up, down + 1, height - 1, weight)

    yield from visit(0, 0, 0, 1)


class DyckPathsTest(unittest.TestCase):
    def test_two_paths_at_semilength_two(self):
        # UUDD has weight 1^4 * 3^4; UDUD has weight 1^4 * 1^4.
        self.assertEqual(list(path_weights(2)), [81, 1])

    def test_counts_and_weights_through_eight(self):
        for n in range(9):
            with self.subTest(n=n):
                weights = list(path_weights(n))
                self.assertEqual(len(weights), comb(2 * n, n) // (n + 1))
                self.assertEqual(sum(weights), weighted_catalan(2, n))
                self.assertEqual(sum(weights), by_first_return(2, n))


if __name__ == '__main__':
    unittest.main()
