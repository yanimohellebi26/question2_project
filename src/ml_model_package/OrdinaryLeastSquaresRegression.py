import numpy as np


class OrdinaryLeastSquaresRegression:
    """
    Ordinary least squares linear regression written with NumPy only.

    Solves min ||[1, X] w - y||^2 with ``numpy.linalg.lstsq`` (stable even when
    X^T X is singular) and exposes the same interface as scikit-learn's
    ``LinearRegression``: ``fit``, ``predict``, ``coef_`` and ``intercept_``.
    """

    def __init__(self):
        self.coef_ = None
        self.intercept_ = 0.0

    def fit(self, X, y):
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float).ravel()
        if X.ndim != 2:
            raise ValueError("X must be a 2D array")
        if X.shape[0] != y.shape[0]:
            raise ValueError("X and y must have the same number of samples")

        design = np.hstack([np.ones((X.shape[0], 1)), X])
        weights, *_ = np.linalg.lstsq(design, y, rcond=None)
        self.intercept_ = float(weights[0])
        self.coef_ = weights[1:]
        return self

    def predict(self, X):
        if self.coef_ is None:
            raise RuntimeError("Model not fitted yet: call fit() first")
        X = np.asarray(X, dtype=float)
        return X @ self.coef_ + self.intercept_

    @property
    def coefs_(self):
        """Alias kept for backward compatibility with the first version."""
        return self.coef_
