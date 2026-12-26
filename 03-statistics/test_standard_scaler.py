import numpy as np
import pytest

from standard_scaler import StandardScaler


def test_fit_transform():
    scaler = StandardScaler()
    X = np.array([[0, 10], [2, 14]])

    expected = np.array([[-1, -1], [1, 1]])

    assert scaler.fit_transform(X) == pytest.approx(expected)


def test_transform_uses_train_statistics():
    scaler = StandardScaler()

    X_train = np.array([[0, 10], [2, 14]])
    X_test = np.array([[3, 16]])

    scaler.fit(X_train)

    expected = np.array([[2, 2]])

    assert scaler.transform(X_test) == pytest.approx(expected)


def test_constant_feature():
    scaler = StandardScaler()
    X = np.array([[10, 5], [20, 5]])

    expected = np.array([[-1, 0], [1, 0]])

    assert scaler.fit_transform(X) == pytest.approx(expected)


def test_transform_before_fit():
    scaler = StandardScaler()

    with pytest.raises(ValueError):
        scaler.transform(np.array([[10, 20]]))


def test_feature_count_mismatch():
    scaler = StandardScaler()
    scaler.fit(np.array([[10, 20], [30, 40]]))

    with pytest.raises(ValueError):
        scaler.transform(np.array([[50]]))


@pytest.mark.parametrize(
    "X",
    [
        np.array([]),
        np.array([10, 20, 30]),
        np.empty((0, 2)),
        np.zeros((2, 2, 2)),
    ],
)
def test_invalid_input(X):
    scaler = StandardScaler()

    with pytest.raises(ValueError):
        scaler.fit(X)
