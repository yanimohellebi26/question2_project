import numpy as np
import pytest
from sklearn.linear_model import LinearRegression

from ml_model_package.OrdinaryLeastSquaresRegression import (
    OrdinaryLeastSquaresRegression,
)


def test_ols_recovers_exact_coefficients_without_noise():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(50, 3))
    true_coef = np.array([2.0, -1.5, 0.5])
    y = X @ true_coef + 4.0

    model = OrdinaryLeastSquaresRegression().fit(X, y)

    np.testing.assert_allclose(model.coef_, true_coef, atol=1e-10)
    assert model.intercept_ == pytest.approx(4.0)
    np.testing.assert_allclose(model.predict(X), y, atol=1e-10)


def test_ols_matches_scikit_learn_linear_regression():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(120, 5))
    y = X @ rng.normal(size=5) + rng.normal(scale=3.0, size=120)

    ours = OrdinaryLeastSquaresRegression().fit(X, y)
    ref = LinearRegression().fit(X, y)

    np.testing.assert_allclose(ours.coef_, ref.coef_, rtol=1e-8)
    assert ours.intercept_ == pytest.approx(ref.intercept_)
    np.testing.assert_allclose(ours.predict(X[:10]), ref.predict(X[:10]), rtol=1e-8)


def test_ols_keeps_legacy_coefs_alias():
    model = OrdinaryLeastSquaresRegression().fit(np.eye(3), np.arange(3.0))
    assert model.coefs_ is model.coef_


def test_ols_predict_before_fit_raises():
    with pytest.raises(RuntimeError):
        OrdinaryLeastSquaresRegression().predict(np.zeros((2, 2)))


def test_ols_rejects_mismatched_shapes():
    with pytest.raises(ValueError):
        OrdinaryLeastSquaresRegression().fit(np.zeros((4, 2)), np.zeros(3))
