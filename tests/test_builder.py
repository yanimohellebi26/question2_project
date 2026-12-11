import json

import numpy as np
import pytest

import ml_model_package.builder as builder


@pytest.mark.parametrize("problem", builder.PROBLEMS)
def test_generate_is_reproducible_with_a_seed(problem):
    X1, y1 = builder.generate(problem, 40, 5, random_state=3)
    X2, y2 = builder.generate(problem, 40, 5, random_state=3)
    assert X1.shape == (40, 5) and y1.shape == (40,)
    np.testing.assert_array_equal(X1, X2)
    np.testing.assert_array_equal(y1, y2)


def test_unknown_problem_raises_value_error():
    with pytest.raises(ValueError):
        builder.generate("clustering", 10, 2)
    with pytest.raises(ValueError):
        builder.learn("clustering", np.zeros((10, 2)), np.zeros(10))


def test_statistics_are_json_serialisable_and_consistent():
    X, y = builder.generate("regression", 200, 3, random_state=0)
    stats = builder.statistics(X, y)

    # Regression: the first version returned NumPy matrices that broke the API JSON
    json.dumps(stats)
    assert set(stats["correlations"]) == {"feature_0", "feature_1", "feature_2"}
    for k, corr in enumerate(stats["correlations"].values()):
        assert -1.0 <= corr <= 1.0
        assert corr == pytest.approx(np.corrcoef(X[:, k], y)[0, 1])
    assert stats["mean_target"] == pytest.approx(y.mean())
    assert stats["std_target"] == pytest.approx(y.std())


@pytest.mark.parametrize("problem", builder.PROBLEMS)
def test_learn_and_predict_pipeline(problem):
    X, y = builder.generate(problem, 150, 4, random_state=0)
    model, error = builder.learn(problem, X, y, random_state=0)
    predictions = builder.predict(model, problem, random_state=1)

    assert isinstance(error, float)
    if problem == "classification":
        assert 0.5 < error <= 1.0  # accuracy, clearly better than chance on this data
        assert set(np.unique(predictions)) <= {0, 1}
    else:
        assert error >= 0.0  # MSE
    assert predictions.shape == (10,)


def test_custom_ols_matches_scikit_learn_in_the_pipeline():
    X, y = builder.generate("regression", 150, 4, random_state=0)
    _, err_ols = builder.learn("ordinaryleastsquaresregression", X, y, random_state=0)
    _, err_sklearn = builder.learn("regression", X, y, random_state=0)
    assert err_ols == pytest.approx(err_sklearn)
