"""Упражнение 01: вычисление описательных статистик с помощью циклов."""

import numpy as np


def analyze_prices_builtin(prices: list[float]) -> dict:
    """Возвращает среднее, максимум и значения выше среднего; {} для пустого списка."""
    if not prices:
        return {}

    count: int = len(prices)
    max_price: float = max(prices)
    sum_price: float = sum(prices)
    avg_price: float = sum_price / count

    price_above_avg = [price for price in prices if price > avg_price]

    return {"average": avg_price, "maximum": max_price, "above_average": price_above_avg}


def analyze_prices(prices: list[float]) -> dict:
    """Возвращает среднее, максимум и значения выше среднего; {} для пустого списка."""
    # TODO: Реализовать самостоятельно, без sum(), max() и сторонних библиотек.
    # Учитывать нулевые и отрицательные значения.
    if not prices:
        return {}

    count: int = 0
    max_price: float = prices[0]
    sum_price: float = 0
    price_above_avg: list[float] = []

    for x in prices:
        count += 1
        if x > max_price:
            max_price = x
        sum_price += x

    for x in prices:
        if x > sum_price / count:
            price_above_avg.append(x)

    return {"average": sum_price / count, "maximum": max_price, "above_average": price_above_avg}


def analyze_prices_numpy(prices: list[float]) -> dict:
    """Вычисляет описательные статистики с помощью NumPy."""

    if not prices:
        return {}

    prices_array = np.array(prices)
    avg_price = float(prices_array.mean())
    max_price = prices_array.max().item()
    prices_above_avg = prices_array[prices_array > avg_price]

    return {"average": avg_price, "maximum": max_price, "above_average": prices_above_avg.tolist()}

def analyze_prices_numpy_native(prices: np.ndarray) -> dict:
    """Вычисляет статистики непосредственно на массиве NumPy."""
    if not(prices.size):
        return {}

    avg_price: float = float(prices.mean())
    max_price: int = prices.max().item()
    prices_above_avg: list = prices[prices > avg_price].tolist()

    return {"average": avg_price, "maximum": max_price, "above_average": prices_above_avg}

if __name__ == "__main__":
    print(analyze_prices([100, 200, 300, 400, 500]))
    print(analyze_prices_builtin([100, 200, 300, 400, 500]))
    print(analyze_prices_numpy([100, 200, 300, 400, 500]))
    print(analyze_prices_numpy_native(np.array([100, 200, 300, 400, 500])))
