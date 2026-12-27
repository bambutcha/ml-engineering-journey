import numpy as np

def train_test_split(
    X: np.ndarray,
    y: np.ndarray,
    test_size: float = 0.2,
    seed: int = 42,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:

    len_x = X.shape[0]
    len_y = y.shape[0]

    rng = np.random.default_rng(seed)
    indices_x = rng.permutation(len_x)
    indices_y = rng.permutation(len_y)

    split_x = int(len(indices_x) * test_size)
    split_y = int(len(indices_y) * test_size)
    x_train_indices = indices_x[split_x:]
    x_test_indices  = indices_x[:split_x]
    y_train_indices = indices_x[split_y:]
    y_test_indices  = indices_x[:split_y]

    x_train = X[x_train_indices]
    x_test  = X[x_test_indices]
    y_train = y[y_train_indices]
    y_test  = y[y_test_indices]

    return x_train, x_test, y_train, y_test


X, y = np.array([[30, 1], [40,2], [50, 2], [60, 3], [70, 3]]), np.array([3, 4, 5, 6, 7])
X_train, X_test, y_train, y_test = train_test_split(X, y)
print(X_train, X_test, y_train, y_test)