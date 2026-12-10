import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)


@pytest.fixture
def aapl_prices():
    return [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 250.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 251.3},
        {"date": "2026-09-30", "ticker": "AAPL", "close": 266.2},
    ]


# 1. cas nominal
def test_calculate_base_100_starts_at_100(aapl_prices):
    result = calculate_base_100(aapl_prices)
    assert result[0] == {"date": "2026-09-01", "ticker": "AAPL", "value": 100.0}


# 2. valeur connue
def test_calculate_base_100_known_value(aapl_prices):
    result = calculate_base_100(aapl_prices)
    assert result[-1]["value"] == pytest.approx(106.48)


def test_calculate_period_return_known_value(aapl_prices):
    assert calculate_period_return(aapl_prices) == pytest.approx(6.48)


# bonus : plusieurs entrées
@pytest.mark.parametrize(
    ("instrument_return", "benchmark_return", "expected"),
    [(6.48, 2.15, 4.33), (2.0, 5.0, -3.0), (1.5, 1.5, 0.0)],
)
def test_calculate_relative_performance(instrument_return, benchmark_return, expected):
    result = calculate_relative_performance(instrument_return, benchmark_return)
    assert result == pytest.approx(expected)


# 3. cas limite
def test_calculate_base_100_single_observation():
    prices = [{"date": "2026-09-01", "ticker": "SP500", "close": 6600.0}]
    assert calculate_base_100(prices) == [{"date": "2026-09-01", "ticker": "SP500", "value": 100.0}]


def test_align_series_keeps_only_common_dates(aapl_prices):
    benchmark = [
        {"date": "2026-09-01", "ticker": "SP500", "close": 6600.0},
        {"date": "2026-09-30", "ticker": "SP500", "close": 6742.0},
    ]
    aligned_instrument, aligned_benchmark = align_series(aapl_prices, benchmark)
    assert [row["date"] for row in aligned_instrument] == ["2026-09-01", "2026-09-30"]
    assert [row["date"] for row in aligned_benchmark] == ["2026-09-01", "2026-09-30"]


# 4. cas d'erreur
def test_calculate_base_100_zero_first_close_raises():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 0.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 1.0},
    ]
    with pytest.raises(ZeroDivisionError):
        calculate_base_100(prices)


def test_calculate_daily_returns_known_values():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
        {"date": "2026-09-03", "ticker": "AAPL", "close": 99.0},
    ]
    result = calculate_daily_returns(prices)
    assert [row["date"] for row in result] == ["2026-09-02", "2026-09-03"]
    assert [row["value"] for row in result] == pytest.approx([10.0, -10.0])


def test_calculate_period_return_empty_series_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])
