from price_analysis import analyze_prices, analyze_prices_builtin


def test_empty_prices():
    assert analyze_prices([]) == {}
    assert analyze_prices_builtin([]) == {}

def test_negative_prices():
    prices: list[float] = [-300, -200, -100]

    expected = {
        "average": -200.0,
        "maximum": -100,
        "above_average": [-100]
    }

    assert analyze_prices(prices) == expected
    assert analyze_prices_builtin(prices) == expected