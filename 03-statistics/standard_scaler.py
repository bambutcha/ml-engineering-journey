import numpy as np
from scaling import validate_not_empty, validate_2d

class StandardScaler:
    def __init__(self):
        self.means: np.ndarray | None = None
        self.stds:  np.ndarray | None = None

    
    def validate_empty_data(self) -> None:
        if self.means is None or self.stds is None:
            raise ValueError("Нет данных для трансформации.")
        if self.means.size == 0 or self.stds.size == 0:
            raise ValueError("Нет данных для трансформации.")


    def fit(self, X: np.ndarray) -> None:
        validate_not_empty(X)
        validate_2d(X)

        self.means = X.mean(axis=0)
        self.stds  = X.std(axis=0)
        self.stds[self.stds == 0] = 1


    def transform(self, X: np.ndarray) -> np.ndarray:
        self.validate_empty_data()
        validate_not_empty(X)
        validate_2d(X)

        if self.means is None or self.stds is None:
            raise ValueError("Сначала необходимо вызвать fit()")

        if not (X.shape[1] == self.means.size):
            raise ValueError("Количество признаков не совпадает с количеством сохранённых средних значений.")

        return (X - self.means) / self.stds


    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        self.fit(X)
        return self.transform(X)