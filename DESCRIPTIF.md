# Python ML Package — Packaging, API & Docker

## Description

A walkthrough of Python project packaging: a small ML pipeline (synthetic data, descriptive statistics, linear models, including an ordinary least squares regression written with NumPy) distributed as a pip-installable package, exposed through a Flask REST API served by Gunicorn, and containerised with Docker.

## What it brings

Writing working Python code is only half the job — packaging it so others can install it, wrapping it in a stable API, and containerising it for deployment is what turns a script into a service. This project covers that cycle, from prototype to installable, documented, containerised API.

## How it works

The `ml_model_package` package (`setup.py`, `src/` layout) contains the `builder` pipeline and the `OrdinaryLeastSquaresRegression` class. A Flask application validates query parameters and exposes the pipeline on `/process`, `/classification/process` and `/regression/process`. The Dockerfile installs the package into a `python:3.12-slim` image and runs the API with Gunicorn as a non-root user. The package can also be built as a `.tar.gz` source distribution.

## Status

Version 0.2.0 — package and API verified locally (HTTP calls on every route, 47 pytest tests). A GitHub Actions workflow runs ruff, the tests on Python 3.10–3.13, then builds the Docker image and calls the API inside the container.

## Tech Stack

`Python` · `Flask` · `Gunicorn` · `Docker` · `scikit-learn` · `NumPy` · setuptools
