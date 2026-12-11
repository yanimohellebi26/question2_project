# ML Package — From Script to Service

## Tagline
Pip-installable ML package exposed via a Flask REST API and containerized with Docker.

## Description
Turns a Python ML prototype into a service: a pip-installable package (synthetic data generation, descriptive statistics, linear models including an OLS regression written with NumPy), exposed through a Flask REST API with input validation, served by Gunicorn in a Docker image, and distributable as a `.tar.gz` archive.

## Motivation
Showcasing software engineering practices for ML — packaging, API design, containerization, and distribution — rather than model accuracy.

## Tech Stack
- **Language**: Python
- **ML**: scikit-learn, NumPy
- **API**: Flask, Gunicorn
- **DevOps**: Docker, GitHub Actions
- **Testing**: pytest, ruff
- **Packaging**: setuptools

## Key Features
- `OrdinaryLeastSquaresRegression` class (NumPy least squares) in a pip-installable package
- REST API with a `/process` endpoint for statistics, training and prediction
- Input validation (bounded, typed query parameters) and JSON error responses
- Docker image on `python:3.12-slim`, non-root user, Gunicorn workers
- Distributable as a `.tar.gz` source archive

## Skills Demonstrated
- Python packaging (setuptools, pip)
- REST API design and implementation
- Docker containerization
- Testing and CI for an ML service (pytest, GitHub Actions with a Docker smoke test)

## Category
`AI/ML` · `DevOps` · `API Design` · `Python`

## Status
Complete (v0.2.0)

## Complexity
⭐⭐ Intermediate

## Links
- GitHub: https://github.com/yanimohellebi26/question2_project
