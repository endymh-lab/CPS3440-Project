import random

import pytest

from src.algorithms import ALGORITHMS, brute_force, divide_conquer, kadane


@pytest.mark.parametrize("fn", ALGORITHMS.values())
def test_known_example(fn):
    buy, sell, profit = fn([7, 1, 5, 3, 6, 4])
    assert (buy, sell) == (1, 4)
    assert profit == pytest.approx(5)


@pytest.mark.parametrize("fn", ALGORITHMS.values())
def test_no_profit(fn):
    assert fn([9, 7, 4, 1])[2] == 0
    assert fn([5])[2] == 0
    assert fn([])[2] == 0


@pytest.mark.parametrize("fn", ALGORITHMS.values())
def test_result_is_a_valid_trade(fn):
    prices = [random.uniform(10, 100) for _ in range(300)]
    buy, sell, profit = fn(prices)
    assert buy <= sell
    assert prices[sell] - prices[buy] == pytest.approx(profit)


def test_all_algorithms_agree_on_random_data():
    random.seed(440)
    for _ in range(300):
        n = random.randint(0, 60)
        prices = [round(random.uniform(1, 100), 2) for _ in range(n)]
        expected = brute_force(prices)[2]
        assert divide_conquer(prices)[2] == pytest.approx(expected)
        assert kadane(prices)[2] == pytest.approx(expected)
