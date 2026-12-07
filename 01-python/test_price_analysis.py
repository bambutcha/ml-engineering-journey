import pytest
from price_analysis import analyze_prices, analyze_prices_builtin, analyze_prices_numpy


@pytest.mark.parametrize(
    "prices, expected",
    [
        ([], {}),
        (
            [100, 200, 300, 400, 500],
            {"average": 300.0, "maximum": 500, "above_average": [400, 500]},
        ),
        ([-300, -200, -100], {"average": -200.0, "maximum": -100, "above_average": [-100]}),
        ([-100, 0, 100, 200], {"average": 50.0, "maximum": 200, "above_average": [100, 200]}),
        ([100, 100, 100], {"average": 100.0, "maximum": 100, "above_average": []}),
        ([100], {"average": 100.0, "maximum": 100, "above_average": []}),
    ],
)
def test_analyze_prices(prices: list[float], expected: dict):
    assert analyze_prices(prices) == expected
    assert analyze_prices_builtin(prices) == expected
    assert analyze_prices_numpy(prices) == expected
