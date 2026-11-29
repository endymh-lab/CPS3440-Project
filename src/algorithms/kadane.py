"""Optimized approach: Kadane's algorithm on daily changes.

One pass. At each day keep the best total of a stretch ending today; restart
the stretch whenever the running total drops to 0 or below.
O(n) time, O(1) extra space.
"""


def kadane(prices):
    """Return (buy_index, sell_index, profit); (0, 0, 0.0) if no gain."""
    best = (0, 0, 0.0)
    running, start = 0.0, 0
    for i in range(1, len(prices)):
        change = prices[i] - prices[i - 1]
        if running <= 0:
            running, start = change, i - 1
        else:
            running += change
        if running > best[2]:
            best = (start, i, running)
    return best
