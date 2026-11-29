"""Baseline: try every (buy, sell) pair. O(n^2) time, O(1) extra space."""


def brute_force(prices):
    """Return (buy_index, sell_index, profit) for the best single trade.

    If no profitable trade exists, returns (0, 0, 0.0).
    """
    best = (0, 0, 0.0)
    n = len(prices)
    for i in range(n):
        for j in range(i + 1, n):
            profit = prices[j] - prices[i]
            if profit > best[2]:
                best = (i, j, profit)
    return best
