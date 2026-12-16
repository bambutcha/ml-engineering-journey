import numpy as np
import pytest

from scaling import standardize, min_max_scale


@pytest.mark.parametrize(
    "numbers_std, expected_std",
    [
        (np.array([2, 2, 6, 6]), np.array([-1, -1, 1, 1])),
        (np.array([0, 0, 8, 8]), np.array([-1, -1, 1, 1])),
        (np.array([10, 20, 30, 40]), np.array([-1.342, -0.447, 0.447, 1.342])),
        (np.array([7, 7, 7]), np.array([0, 0, 0])),
        (np.array([5]), np.array([0])),
    ],
)
@pytest.mark.parametrize(
    "numbers_mm, expected_mm",
    [
        (np.array([10, 20, 30, 40, 50]), np.array([0, 0.25, 0.5, 0.75, 1])),
        (np.array([-10, 0, 10]), np.array([0, 0.5, 1])),
        (np.array([7, 7, 7]), np.array([0, 0, 0])),
        (np.array([5]), np.array([0])),
    ],
)

def test_scaling(numbers_std, expected_std, numbers_mm, expected_mm):
    assert standardize(numbers_std) == pytest.approx(expected_std, 3)
    assert min_max_scale(numbers_mm) == pytest.approx(expected_mm, 3)


def test_empty_numbers():
    with pytest.raises(ValueError):
        standardize(np.array([]))

    with pytest.raises(ValueError):
        min_max_scale(np.array([]))
