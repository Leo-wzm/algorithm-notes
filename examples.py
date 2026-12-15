"""Small experiments for the six notes. Run python -m unittest -v examples."""
import unittest
from itertools import accumulate


def lower_bound(a, target):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] >= target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def prefix(a):
    return [0, *accumulate(a)]


def increments(n, updates):
    delta = [0] * (n + 1)
    for left, right, value in updates:
        delta[left] += value
        delta[right] -= value
    return list(accumulate(delta[:-1]))


def longest_unique(s):
    left = best = 0
    last = {}
    for right, char in enumerate(s):
        left = max(left, last.get(char, -1) + 1)
        best = max(best, right - left + 1)
        last[char] = right
    return best


def ranks(a):
    keys = sorted(set(a))
    return [lower_bound(keys, x) for x in a]


def merge_closed(intervals):
    merged = []
    for left, right in sorted(intervals):
        if merged and left <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], right)
        else:
            merged.append([left, right])
    return merged


class Boundaries(unittest.TestCase):
    def test_search(self):
        self.assertEqual(lower_bound([2, 4, 4, 9], 4), 1)
        self.assertEqual(lower_bound([], 2), 0)
        self.assertEqual(lower_bound([1], 2), 1)

    def test_prefix(self):
        p = prefix([3, -2, 5])
        self.assertEqual(p[3] - p[1], 3)
        self.assertEqual(p[3] - p[0], 6)

    def test_delta(self):
        self.assertEqual(increments(3, [(1, 3, 7), (0, 2, -1)]), [-1, 6, 7])

    def test_window(self):
        self.assertEqual(longest_unique("abba"), 2)
        self.assertEqual(longest_unique(""), 0)

    def test_ranks(self):
        self.assertEqual(ranks([100, -5, 100, 8]), [2, 0, 2, 1])

    def test_merge(self):
        self.assertEqual(merge_closed([(3, 5), (1, 3)]), [[1, 5]])
        self.assertEqual(merge_closed([(1, 9), (2, 4), (10, 11)]), [[1, 9], [10, 11]])
