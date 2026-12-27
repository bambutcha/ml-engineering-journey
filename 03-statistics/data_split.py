import numpy as np

def train_test_split(
    X: np.ndarray,
    y: np.ndarray,
    test_size: float = 0.2,
    seed: int = 42,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:

    len_x = X.shape[0]
    len_y = y.shape[0]

    if len_x != len_y:
        raise ValueError("Неполные данные.")

    if test_size >= 1 or test_size <= 0:
        raise ValueError("Коэфициент выборки должен быть от 0 до 1 не включительно.")

    rng = np.random.default_rng(seed)
    indices = rng.permutation(len_x)

    split_x = int(len(indices) * test_size)
    split_y = int(len(indices) * test_size)
    x_train_indices = indices[split_x:]
    x_test_indices  = indices[:split_x]
    y_train_indices = indices[split_y:]
    y_test_indices  = indices[:split_y]

    x_train = X[x_train_indices]
    x_test  = X[x_test_indices]
    y_train = y[y_train_indices]
    y_test  = y[y_test_indices]

    if np.size(x_train) == 0 or np.size(x_test) == 0 or np.size(y_train) == 0 or np.size(y_test) == 0:
        raise ValueError("После разделения одна из выборок пуста.")

    return x_train, x_test, y_train, y_test

if __name__ == "__main__":

    X, y = np.array([[30, 1], [40,2], [50, 2], [60, 3], [70, 3]]), np.array([3, 4, 5, 6, 7])
    X_train, X_test, y_train, y_test = train_test_split(X, y)
    print(X_train, X_test, y_train, y_test)