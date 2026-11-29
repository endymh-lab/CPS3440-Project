"""Efficient approach: divide and conquer maximum subarray.

Buying on day i and selling on day j equals the sum of daily changes
d[i] .. d[j-1]. So the best trade is the maximum-sum subarray of the changes.
Split in half: the best subarray is in the left half, the right half, or
crosses the middle. T(n) = 2T(n/2) + O(n) -> O(n log n). Space: O(log n) stack
(plus the O(n) list of changes).
"""


def _best(d, lo, hi):
    """Best non-empty subarray of d[lo..hi] as (sum, left, right)."""
    if lo == hi:
        return (d[lo], lo, lo)
    mid = (lo + hi) // 2
    left = _best(d, lo, mid)
    right = _best(d, mid + 1, hi)

    # Best subarray that crosses the middle: grow outward from mid.
    total, left_sum, li = 0.0, float("-inf"), mid
    for i in range(mid, lo - 1, -1):
        total += d[i]
        if total > left_sum:
            left_sum, li = total, i
    total, right_sum, rj = 0.0, float("-inf"), mid + 1
    for j in range(mid + 1, hi + 1):
        total += d[j]
        if total > right_sum:
            right_sum, rj = total, j
    cross = (left_sum + right_sum, li, rj)

    return max(left, right, cross, key=lambda t: t[0])


def divide_conquer(prices):
    """Return (buy_index, sell_index, profit); (0, 0, 0.0) if no gain."""
    n = len(prices)
    if n < 2:
        return (0, 0, 0.0)
    d = [prices[i + 1] - prices[i] for i in range(n - 1)]
    total, left, right = _best(d, 0, n - 2)
    if total <= 0:
        return (0, 0, 0.0)
    return (left, right + 1, total)
