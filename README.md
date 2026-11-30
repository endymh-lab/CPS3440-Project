# NVDA Max-Profit Analyzer

**CPS 3440 Analysis of Algorithms, Fall 2026, Kean University**

We analyze historical NVIDIA (NVDA) stock prices to find the best day to buy and the best day to sell, using three algorithms of different speeds. We then benchmark how each one scales as the data grows. This project is analysis of past prices, **not price prediction**.

## 1. Problem description
Given a list of daily closing prices, which single buy day and later sell day would have produced the largest profit? This is equivalent to the maximum-subarray problem on the daily price changes. We compare a slow baseline, a divide-and-conquer approach, and a linear-time approach to show how algorithm choice affects speed on real financial data.

## 2. Screenshot / visualization
![Runtime vs input size](figures/runtime.png)

Live website with an interactive demo: https://endymh-lab.github.io/CPS3440-Project/

## 3. Dataset and source
- **Source:** [Nvidia Historical Stock Data (Kaggle)](https://www.kaggle.com/datasets/acarmehmet/nvidia-historical-stock-data)
- **Records and date range:** 6,290 trading days, October 21, 1999 to October 21, 2024
- **Fields used:** Date and Close. The file also has Open, High, Low, and Volume, which we do not use. Prices appear to be split-adjusted.
- **Preprocessing:** sorted by date, converted prices to numbers, and removed rows with a missing date or price. We found no missing values and no duplicate dates, so no rows were removed.
- **Larger test sizes (100K, 1M rows):** the file has only 6,290 rows, so for the 100,000 and 1,000,000 row timing tests we extended the series by repeating NVDA's real daily price changes end to end. This is used only for timing, not for the buy/sell analysis.
- **Limitations:** the data ends in October 2024 and covers a single stock that rose over the period.
- **License:** see the license listed on the Kaggle dataset page.
- The CSV is not committed. Download it from Kaggle and save it as `data/NVDA.csv`.

## 4. Algorithms implemented
All three are written by us, with no library shortcuts. Each returns `(buy_index, sell_index, profit)`.

1. **Brute force (baseline):** checks every buy day and every later sell day.
2. **Divide and conquer (efficient):** splits the daily changes in half; the best window is in the left half, the right half, or crosses the middle.
3. **Kadane's algorithm (optimized):** one pass through the data, tracking the best running window.

## 5. Complexity summary
| Algorithm | Time | Extra space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Divide and conquer | O(n log n) | O(log n) |
| Kadane | O(n) | O(1) |

## 6. Major experimental results
Median runtime in milliseconds over 5 trials. Brute force is skipped above 10,000 rows because it would take hours. Raw numbers are in `results/benchmark_results.csv`.

| Input size | Brute force | Divide and conquer | Kadane |
|---|---|---|---|
| 1,000 | 16.123 ms | 1.128 ms | 0.061 ms |
| 10,000 | 1,801.496 ms (about 1.8 s) | 14.234 ms | 0.750 ms |
| 100,000 | skipped (would take hours) | 156.057 ms | 10.357 ms |
| 1,000,000 | skipped (would take hours) | 1,726.171 ms (about 1.7 s) | 61.525 ms |

**Environment:** Python 3.12.3, one core of an Intel Xeon 2.10 GHz, Linux cloud container.

**Did measurements match theory?** Largely, yes. When the input grew 10x (1,000 to 10,000 rows), brute force took about 112x longer, close to the 100x predicted for O(n²). Divide and conquer grew about 11x per 10x step, as expected for O(n log n). Kadane grew about 12x to 14x for the first two steps, consistent with O(n), but only about 6x from 100,000 to 1,000,000 rows, likely due to measurement noise and caching effects. At 10,000 rows Kadane was about 2,400x faster than brute force and divide and conquer about 127x faster. At 1,000,000 rows Kadane was about 28x faster than divide and conquer.

**Best buy/sell window by period** (all three algorithms agree on the profit):

| Period | Days | Buy | Sell | Profit per share |
|---|---|---|---|---|
| 1999 to 2010 | 2,817 | Oct 28, 1999 at $0.04 | Oct 17, 2007 at $0.91 | $0.87 |
| 2011 to 2020 | 2,517 | Nov 16, 2012 at $0.26 | Nov 6, 2020 at $14.52 | $14.26 |
| 2021 to 2024 | 956 | Oct 14, 2022 at $11.22 | Oct 21, 2024 at $143.71 | $132.49 |

This is analysis of past data, not investment advice or a prediction.

## 7. Technologies used
Python 3, pandas, matplotlib, pytest, yfinance (optional), GitHub, GitHub Pages.

## 8. Installation instructions
```bash
git clone https://github.com/endymh-lab/CPS3440-Project.git
cd CPS3440-Project
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Then download the dataset from Kaggle and save it as `data/NVDA.csv`.

## 9. How to run the project
```bash
# Find the best buy/sell window with all three algorithms
python -m src.cli --csv data/NVDA.csv --start 2015-01-01 --end 2020-12-31

# Run the benchmarks (writes to results/ and figures/)
python benchmarks/run_benchmarks.py --csv data/NVDA.csv
```

## 10. Testing instructions
```bash
python -m pytest tests/
```
The tests check known examples, no-profit cases, and that all three algorithms agree on random data.

## 11. Project structure
```
src/algorithms/   brute_force.py, divide_conquer.py, kadane.py
src/              data_loader.py, cli.py
tests/            test_algorithms.py
benchmarks/       run_benchmarks.py
results/          benchmark output tables
figures/          charts
docs/             technical paper and outlines
presentation/     slides
index.html        GitHub Pages website
```

## 12. Contributors and their roles
See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) for the full breakdown.

| Member | Role |
|---|---|
| Endy Hernandez | Benchmarking, charts, and website |
| Mohamed Mahmoud | Technical paper and presentation slides |
| David Mantilla | Brute force algorithm, tests, and presentation slides |
| Kyron Nicome | Divide-and-conquer algorithm, tests, and presentation slides |
| Angelo Ebersole | Presentation slides |

## 13. GitHub Pages website
https://endymh-lab.github.io/CPS3440-Project/

## 14. Technical paper
[Technical Paper](https://docs.google.com/document/d/16dvy70OwHwC66WcvTrFoWJc0eR_nz1vH/edit#heading=h.n00eluhk4ynv)

## 15. Presentation
[Google Slides presentation](https://docs.google.com/presentation/d/1rM4b4HYKq6ne0tCXuWrXCAXHIAWELuxF/edit?slide=id.p1#slide=id.p1)
