"""Command-line tool: find the best buy/sell window with all three algorithms.

Example:
    python -m src.cli --csv data/NVDA.csv --start 2015-01-01 --end 2020-12-31
"""
import argparse
import time

from src.algorithms import ALGORITHMS
from src.data_loader import load_prices


def main():
    ap = argparse.ArgumentParser(description="NVDA best buy/sell window analyzer")
    ap.add_argument("--csv", default="data/NVDA.csv")
    ap.add_argument("--start")
    ap.add_argument("--end")
    args = ap.parse_args()

    dates, prices = load_prices(args.csv, args.start, args.end)
    print(f"{len(prices):,} trading days, {dates[0].date()} to {dates[-1].date()}\n")
    for name, fn in ALGORITHMS.items():
        t0 = time.perf_counter()
        buy, sell, profit = fn(prices)
        secs = time.perf_counter() - t0
        print(f"{name:15} buy {dates[buy].date()} (${prices[buy]:.2f})  "
              f"sell {dates[sell].date()} (${prices[sell]:.2f})  "
              f"profit ${profit:.2f}  [{secs:.4f}s]")


if __name__ == "__main__":
    main()
