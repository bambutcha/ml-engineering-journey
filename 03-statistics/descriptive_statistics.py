def variance(numbers: list[float]) -> float:
    """Вычисляет дисперсию."""
    if not numbers:
        raise ValueError("Список чисел не должен быть пустым")

    var = 0
    n = len(numbers)
    avg = sum(numbers) / n

    for number in numbers:
        var += (number - avg) ** 2

    return var / n


def standard_deviation(numbers: list[float]) -> float:
    """Вычисляет стандартное отклонение."""

    return variance(numbers) ** 0.5


import numpy as np


def variance_numpy(numbers: np.ndarray) -> float:
    """Вычисляет дисперсию с помощью векторизации."""
    if not np.size(numbers):
        raise ValueError("Список чисел не должен быть пустым")

    return (np.sum((numbers - numbers.mean()) ** 2)) / len(numbers)


def standard_deviation_numpy(numbers: np.ndarray) -> float:
    """Вычисляет стандартное отклонение с помощью NumPy."""
    return variance_numpy(numbers) ** 0.5
