"""Time all three algorithms at growing input sizes.

    python benchmarks/run_benchmarks.py --csv data/NVDA.csv

Writes results/benchmark_results.csv and figures/runtime.png.
Brute force is skipped above BRUTE_FORCE_MAX (it would take hours).
"""
import argparse
import csv
import os
import random
import statistics
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.algorithms import ALGORITHMS  # noqa: E402
from src.data_loader import extend_to, load_prices  # noqa: E402

SIZES = [1_000, 10_000, 100_000, 1_000_000]
BRUTE_FORCE_MAX = 10_000
TRIALS = 5
# Small inputs finish in microseconds and are noisy, so repeat them more.
TRIALS_BY_SIZE = {1_000: 31, 10_000: 11}


def time_one(fn, prices):
    runs = []
    for _ in range(TRIALS_BY_SIZE.get(len(prices), TRIALS)):
        t0 = time.perf_counter()
        fn(prices)
        runs.append(time.perf_counter() - t0)
    return statistics.median(runs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="data/NVDA.csv")
    args = ap.parse_args()

    if os.path.exists(args.csv):
        _, base = load_prices(args.csv)
        source = args.csv
    else:
        print("WARNING: no CSV found, using SIMULATED prices. Not valid for final results.")
        random.seed(1)
        base = [20.0]
        for _ in range(6000):
            base.append(base[-1] * (1 + random.gauss(0.001, 0.03)))
        source = "simulated"

    os.makedirs("results", exist_ok=True)
    os.makedirs("figures", exist_ok=True)
    rows = []
    for n in SIZES:
        prices = extend_to(base, n)
        for name, fn in ALGORITHMS.items():
            if name == "brute_force" and n > BRUTE_FORCE_MAX:
                rows.append((n, name, ""))
                continue
            secs = time_one(fn, prices)
            rows.append((n, name, secs))
            print(f"n={n:>9,}  {name:15} {secs:.6f}s")

    with open("results/benchmark_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "algorithm", "median_seconds", f"source={source}"])
        w.writerows(rows)

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        for name in ALGORITHMS:
            pts = [(n, s) for n, a, s in rows if a == name and s != ""]
            plt.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=name)
        plt.xscale("log")
        plt.yscale("log")
        plt.xlabel("Input size (days)")
        plt.ylabel("Median runtime (seconds)")
        plt.title("Runtime vs input size")
        plt.legend()
        plt.grid(True, which="both", alpha=0.3)
        plt.savefig("figures/runtime.png", dpi=150, bbox_inches="tight")
        print("Saved figures/runtime.png")
    except ImportError:
        print("matplotlib not installed; skipped the chart.")


if __name__ == "__main__":
    main()
