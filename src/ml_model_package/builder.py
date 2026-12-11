#!/usr/bin/env python
# coding: utf-8
"""
Small ML pipeline: generate a synthetic dataset, describe it, fit a linear
model and predict on fresh data.

Supported problems:
- ``classification``: Linear Discriminant Analysis, scored with accuracy;
- ``regression``: scikit-learn ``LinearRegression``, scored with MSE;
- ``ordinaryleastsquaresregression``: the NumPy OLS implementation of this
  package, scored with MSE.
"""
import json
import logging

import numpy as np
from sklearn.datasets import make_classification, make_regression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score, confusion_matrix, mean_squared_error
from sklearn.model_selection import train_test_split

from .OrdinaryLeastSquaresRegression import OrdinaryLeastSquaresRegression

logger = logging.getLogger(__name__)

PROBLEMS = ("classification", "regression", "ordinaryleastsquaresregression")
REGRESSION_PROBLEMS = ("regression", "ordinaryleastsquaresregression")


def _check_problem(problem):
    if problem not in PROBLEMS:
        raise ValueError("Unknown problem {!r}, expected one of {}".format(problem, PROBLEMS))


def generate(problem, n_samples, n_features, random_state=None):
    """
    Generate a dataset
    """
    _check_problem(problem)
    if problem == "classification":
        logger.info("Generate a classification dataset with %d samples, %d features and 2 classes",
                    n_samples, n_features)
        X, y = make_classification(n_samples=n_samples, n_features=n_features, n_classes=2,
                                   random_state=random_state)
    else:
        logger.info("Generate a regression dataset with %d samples and %d features",
                    n_samples, n_features)
        X, y = make_regression(n_samples=n_samples, n_features=n_features, noise=10,
                               random_state=random_state)
    return X, y


def get_metric(problem):
    """
    Get the metric for computing the model performances
    """
    _check_problem(problem)
    if problem == "classification":
        return accuracy_score
    return mean_squared_error


def learn(problem, X, y, random_state=None):
    """
    Learn a linear model on a train split and return it with its test error
    (accuracy for classification, MSE for regression).
    """
    _check_problem(problem)
    if problem == "classification":
        model = LinearDiscriminantAnalysis()
    elif problem == "regression":
        model = LinearRegression()
    else:
        model = OrdinaryLeastSquaresRegression()
    logger.info("Learning a %s", type(model).__name__)

    # Train/test splitting
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.33,
                                                        random_state=random_state)

    # Model fitting
    model.fit(X_train, y_train)

    # Compute the model error
    y_pred = model.predict(X_test)
    error = float(get_metric(problem)(y_test, y_pred))
    logger.info("Model error: %.4f", error)

    if problem == "classification":
        logger.info("Confusion matrix:\n%s", confusion_matrix(y_test, y_pred))

    return model, error


def predict(model, problem, n_samples=10, random_state=None):
    """
    Predict on a freshly generated dataset with the same number of features
    """
    logger.info("Predict on a new dataset of %d values", n_samples)
    coefs = np.asarray(model.coef_).ravel()
    X, _ = generate(problem, n_samples, len(coefs), random_state=random_state)
    return model.predict(X)


def target_statistics(y):
    """
    Stats for the target vector
    """
    mean_target = float(np.mean(y))
    std_target = float(np.std(y))
    logger.info("Statistics of the target. Mean = %s, std = %s", mean_target, std_target)
    return mean_target, std_target


def features_statistics(X):
    """
    Stats for the features
    """
    mean_features = {"feature_{}".format(k): float(np.mean(X[:, k])) for k in range(X.shape[1])}
    logger.info("Mean values of the features:\n%s", json.dumps(mean_features, indent=4))

    std_features = {"feature_{}".format(k): float(np.std(X[:, k])) for k in range(X.shape[1])}
    logger.info("Std values of the features:\n%s", json.dumps(std_features, indent=4))

    return mean_features, std_features


def correlation(X, y):
    """
    Pearson correlation coefficient between each feature and the target
    """
    corr_coefs = {"feature_{}".format(k): float(np.corrcoef(X[:, k], y)[0, 1])
                  for k in range(X.shape[1])}
    log_correlations(X, y)
    return corr_coefs


def statistics(X, y):
    """
    Compute descriptive statistics from the data (JSON-serialisable dict)
    """
    mean_target, std_target = target_statistics(y)
    mean_features, std_features = features_statistics(X)
    corr_coefs = correlation(X, y)

    return {
        "mean_target": mean_target,
        "std_target": std_target,
        "mean_features": mean_features,
        "std_features": std_features,
        "correlations": corr_coefs
    }


def log_correlations(X, y):
    """
    Log the correlation matrix of the dataset (features and target)
    """
    dataset = np.concatenate([X, y.reshape(-1, 1)], axis=1)
    logger.info("Dataset correlation matrix:\n%s", np.round(np.corrcoef(dataset, rowvar=False), 2))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    for problem in PROBLEMS:
        X, y = generate(problem, n_samples=100, n_features=5, random_state=0)
        stats = statistics(X, y)
        model, error = learn(problem, X, y, random_state=0)
        predictions = predict(model, problem, random_state=1)
        print("{}: error={:.4f}, predictions={}".format(problem, error, np.round(predictions, 2)))
