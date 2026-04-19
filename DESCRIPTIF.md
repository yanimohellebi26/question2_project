# Python ML Package — Packaging, API & Docker

## Description

A complete walkthrough of modern Python project packaging: a custom ordinary least squares regression implementation distributed as a pip-installable package, exposed through a documented REST API, and containerised with Docker for reproducible deployment.

## What it brings

Writing working Python code is only half the job — packaging it so others can install it, wrapping it in a stable API, and containerising it for deployment is what turns a script into a product. This project shows the full cycle from prototype to distributable, documented, containerised service.

## How it works

The `OrdinaryLeastSquaresRegression` class is encapsulated in a pip package with a `setup.py` configuration. A FastAPI application exposes prediction endpoints and is fully documented through Swagger UI at `/docs`. A multi-stage Dockerfile produces a lean, production-ready image. The package is also distributed as a `.tar.gz` archive for direct installation without PyPI.

## Status

✅ Complete — package built, API running, Docker image verified.

## Tech Stack

`Python` · `FastAPI` · `Docker` · `scikit-learn` · `Pydantic` · pip Packaging
