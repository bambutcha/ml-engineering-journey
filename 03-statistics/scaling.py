import numpy as np


def validate_not_empty(np_array: np.ndarray) -> None:
    if np_array.size == 0:
        raise ValueError("Данные не должны отсутствовать")


def standardize(numbers: np.ndarray) -> np.ndarray:
    """Выполняет стандартизацию данных."""
    validate_not_empty(numbers)

    avg = numbers.mean()
    std = numbers.std()

    if not std:
        std = 1

    return (numbers - avg) / std


def min_max_scale(numbers: np.ndarray) -> np.ndarray:
    """Выполняет Min-Max нормализацию данных."""
    validate_not_empty(numbers)

    minimum = np.min(numbers)
    maximum = np.max(numbers)
    max_minus_min = maximum - minimum

    if max_minus_min == 0:
        max_minus_min = 1

    return (numbers - minimum) / max_minus_min
