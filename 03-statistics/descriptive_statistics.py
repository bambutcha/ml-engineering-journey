def variance(numbers: list[float]) -> float:
    """Вычисляет дисперсию."""
    if not numbers:
        raise ValueError("Список чисел не должен быть пустым")

    var = 0
    n   = len(numbers)
    avg = sum(numbers) / n

    for number in numbers:
        var += (number - avg)**2

    return var/n


def standard_deviation(numbers: list[float]) -> float:
    """Вычисляет стандартное отклонение."""

    return variance(numbers)**0.5



    