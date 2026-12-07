"""Упражнение 01: вычисление описательных статистик с помощью циклов."""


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


if __name__ == "__main__":
    print(analyze_prices([100, 200, 300, 400, 500]))
