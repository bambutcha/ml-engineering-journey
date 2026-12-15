def variance(numbers: list[float]) -> float:
    """Вычисляет дисперсию."""
    if not numbers:
        raise ValueError

    n   = len(numbers)
    avg = sum(numbers) / n

    for number in numbers:
        var += (number - avg)**2

    return var/n


def standard_deviation(numbers: list[float]) -> float:
    """Вычисляет стандартное отклонение."""
    if not numbers:
        raise ValueError

    return variance(numbers)**0.5



    