import numpy as np
import pytest

from scaling import standardize, min_max_scale, standardize_features, min_max_scale_features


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
def test_standardize(numbers, expected):
    assert standardize(numbers) == pytest.approx(expected, abs=0.001)


@pytest.mark.parametrize(
    "numbers, expected",
    [
        (np.array([10, 20, 30, 40, 50]), np.array([0, 0.25, 0.5, 0.75, 1])),
        (np.array([-10, 0, 10]), np.array([0, 0.5, 1])),
        (np.array([7, 7, 7]), np.array([0, 0, 0])),
        (np.array([5]), np.array([0])),
    ],
)
def test_min_max_scale(numbers, expected):
    assert min_max_scale(numbers) == pytest.approx(expected, abs=0.001)


@pytest.mark.parametrize(
    "numbers, expected",
    [
        (
            np.array([[10, 100], [20, 200], [30, 300]]),
            np.array([[-1.22474487, -1.22474487], [0.0, 0.0], [1.22474487, 1.22474487]]),
        ),
        (
            np.array([[10, 5], [20, 5], [30, 5]]),
            np.array([[-1.22474487, 0.0], [0.0, 0.0], [1.22474487, 0.0]]),
        ),
    ],
)
def test_standardize_features(numbers, expected):
    assert standardize_features(numbers) == pytest.approx(expected, abs=0.001)


@pytest.mark.parametrize(
    "numbers, expected",
    [
        (
            np.array([[10, 100, 5], [20, 200, 5], [30, 500, 5]]),
            np.array([[0.0, 0.0, 0.0], [0.5, 0.25, 0.0], [1.0, 1.0, 0.0]]),
        ),
    ],
)
def test_min_max_scale_features(numbers, expected):
    assert min_max_scale_features(numbers) == pytest.approx(expected, abs=0.001)


def test_empty_numbers():
    with pytest.raises(ValueError):
        standardize(np.array([]))

    with pytest.raises(ValueError):
        min_max_scale(np.array([]))

    with pytest.raises(ValueError):
        standardize_features(np.array([]))

    with pytest.raises(ValueError):
        standardize_features(np.array([25, 15, 38]))

    with pytest.raises(ValueError):
        min_max_scale_features(np.array([]))

    with pytest.raises(ValueError):
        min_max_scale_features(np.array([25, 15, 38]))
