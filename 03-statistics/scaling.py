import numpy as np


def standardize(numbers: np.ndarray) -> np.ndarray:
    """Выполняет стандартизацию данных."""
    if numbers.size == 0:
        raise ValueError("Данные не должны отсутствовать")

    avg = numbers.mean()
    std = numbers.std()

    if not std:
        std = 1

    return (numbers - avg) / std


print(standardize(np.array([2, 2, 6, 6])))
