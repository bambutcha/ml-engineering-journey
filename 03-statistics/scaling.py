import numpy as np


def validate_not_empty(np_array: np.ndarray) -> None:
    if np_array.size == 0:
        raise ValueError("Данные не должны отсутствовать")


def validate_2d(np_array: np.ndarray) -> None:
    if np_array.ndim != 2:
        raise ValueError("Массив должен быть двумерным")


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


def standardize_features(numbers: np.ndarray) -> np.ndarray:
    """Выполняет стандартизацию данных двумерного массива."""
    validate_not_empty(numbers)
    validate_2d(numbers)

    means = numbers.mean(axis=0)
    stds = numbers.std(axis=0)
    stds[stds == 0] = 1

    return (numbers - means) / stds


def min_max_scale_features(numbers: np.ndarray) -> np.ndarray:
    """Выполняет Min-Max нормализацию данных двумерного массива."""
    validate_not_empty(numbers)
    validate_2d(numbers)

    minimum = np.min(numbers, axis=0)
    maximum = np.max(numbers, axis=0)
    max_minus_min = maximum - minimum
    max_minus_min[max_minus_min == 0] = 1

    return (numbers - minimum) / max_minus_min
