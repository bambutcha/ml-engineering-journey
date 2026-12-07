"""Упражнение 01: вычисление описательных статистик с помощью циклов."""


def analyze_prices(prices: list[float]) -> dict:
    """Возвращает среднее, максимум и значения выше среднего; {} для пустого списка."""
    # TODO: Реализовать самостоятельно, без sum(), max() и сторонних библиотек.
    # Учитывать нулевые и отрицательные значения.
    if not prices:
        return {}

    cnt: int = 0
    maxPrice: float = -1
    sumPrice: float = 0
    avgPrice: float = -1
    priceUpAvg: list = []
    
    for x in prices:
        if x >= 0:
            cnt+=1
            if x > maxPrice: maxPrice = x
            sumPrice += x
    
    avgPrice = sumPrice / cnt

    for x in prices:
        if x > avgPrice:
            priceUpAvg.append(x)

    return {"average": avgPrice, "maximum": maxPrice, "above_average": priceUpAvg}


if __name__ == "__main__":
    print(analyze_prices([100, 200, 300, 400, 500]))
