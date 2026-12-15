import numpy as np
import pytest

from descriptive_statistics import (
    variance,
    standard_deviation,
    variance_numpy,
    standard_deviation_numpy,
)


@pytest.mark.parametrize(
    "numbers, expected_var, expected_std",
    [
        ([2, 2, 6, 6], 4, 2),
        ([0, 0, 8, 8], 16, 4),
        ([5, 5, 5], 0, 0),
        ([10], 0, 0),
        ([-2, 0, 2], 8 / 3, (8 / 3) ** 0.5),
    ],
)
def test_statistics(numbers, expected_var, expected_std):
    assert variance(numbers) == pytest.approx(expected_var)
    assert standard_deviation(numbers) == pytest.approx(expected_std)

    new_numbers = np.array(numbers)

    assert variance_numpy(new_numbers) == pytest.approx(expected_var)
    assert standard_deviation_numpy(new_numbers) == pytest.approx(expected_std)


def test_empty_numbers():
    with pytest.raises(ValueError):
        variance([])

    with pytest.raises(ValueError):
        standard_deviation([])

    with pytest.raises(ValueError):
        variance_numpy(np.array([]))

    with pytest.raises(ValueError):
        standard_deviation_numpy(np.array([]))
