"""Replay the 396 versus 402 wall example using witnesses.csv."""

import csv
from pathlib import Path


def subset_sum(weights, mask):
    return sum(value for i, value in enumerate(weights) if mask & (1 << i))


def main():
    base = (35, 73, 96, 143, 192, 402, 420, 804)
    left, right = 23, 32
    with Path(__file__).with_name('witnesses.csv').open(newline='') as stream:
        row = next(row for row in csv.DictReader(stream)
                   if (int(row['left_mask']), int(row['right_mask'])) == (left, right))
    flipped = tuple(int(row[f'w{i}']) for i in range(1, 9))
    original_gap = subset_sum(base, right) - subset_sum(base, left)
    reversed_gap = subset_sum(flipped, left) - subset_sum(flipped, right)
    assert (original_gap, reversed_gap) == (6, 1)
    wall = tuple(reversed_gap * old + original_gap * new
                 for old, new in zip(base, flipped))
    assert wall == (131, 265, 348, 515, 696, 1440, 1512, 2892)
    assert subset_sum(wall, left) == subset_sum(wall, right) == 1440
    common = [mask for mask in range(256) if not mask & (left | right)]
    assert common == [0, 8, 64, 72, 128, 136, 192, 200]
    order = sorted(range(256), key=lambda mask: subset_sum(base, mask))
    print('common mask | left mask | right mask | original sums | reversed sums | wall sum')
    for mask in common:
        a, b = left | mask, right | mask
        assert order.index(b) == order.index(a) + 1
        old = subset_sum(base, a), subset_sum(base, b)
        new = subset_sum(flipped, a), subset_sum(flipped, b)
        assert old[1] - old[0] == 6 and new[0] - new[1] == 1
        total = subset_sum(wall, a)
        assert total == subset_sum(wall, b)
        print(mask, a, b, old, new, total, sep=' | ')
    print(f'original gap={original_gap}; reversed gap={reversed_gap}; wall={wall}')


if __name__ == '__main__':
    main()
