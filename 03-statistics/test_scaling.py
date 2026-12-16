import numpy as np
import pytest

from scaling import standardize


@pytest.mark.parametrize(
    "numbers, expected",
    [
        (np.array([2, 2, 6, 6]), np.array([-1, -1, 1, 1])),
        (np.array([0, 0, 8, 8]), np.array([-1, -1, 1, 1])),
        (np.array([10, 20, 30, 40]), np.array([-1.342, -0.447, 0.447, 1.342])),
        (np.array([7, 7, 7]), np.array([0, 0, 0])),
        (np.array([5]), np.array([0])),
    ],
)
def test_scaling(numbers, expected):
    assert standardize(numbers) == pytest.approx(expected, 3)


def test_empty_numbers():
    with pytest.raises(ValueError):
        standardize(np.array([]))
