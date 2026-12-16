import numpy as np


def isEmpty(np_array: np.ndarray):
    if np_array.size == 0:
        raise ValueError("Данные не должны отсутствовать")


def standardize(numbers: np.ndarray) -> np.ndarray:
    """Выполняет стандартизацию данных."""
    isEmpty(numbers)

    avg = numbers.mean()
    std = numbers.std()

    if not std:
        std = 1

    return (numbers - avg) / std


def min_max_scale(numbers: np.ndarray) -> np.ndarray:
    """Выполняет Min-Max нормализацию данных."""
    minimum = min(numbers)
    maximum = max(numbers)
    max_minus_min = maximum - minimum

    if max_minus_min == 0:
        max_minus_min = 1

    return (numbers - minimum) / max_minus_min
