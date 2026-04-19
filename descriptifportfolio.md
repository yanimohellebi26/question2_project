# ML Package — From Script to Production Service

## Tagline
Pip-installable ML package exposed via Flask REST API and containerized with Docker.

## Description
Demonstrates the full lifecycle of turning a Python ML prototype into a production-ready service: a pip-installable package containing an OLS regression model, exposed through a Flask REST API with input validation, containerized in a multi-stage Docker image, and distributable as a `.tar.gz` archive.

## Motivation
Showcasing software engineering best practices for ML — packaging, API design, containerization, and distribution — not just model accuracy.

## Tech Stack
- **Language**: Python
- **ML**: scikit-learn, NumPy
- **API**: Flask, Gunicorn
- **DevOps**: Docker (multi-stage build)
- **Packaging**: setuptools
- **Visualization**: Matplotlib, Plotly

## Key Features
- Custom `OrdinaryLeastSquaresRegression` class in a pip-installable package
- REST API with `/process` endpoint for training, prediction, and statistics
- Input validation with typed query parameters and error handling
- Multi-stage Dockerfile for lean production image
- Distributable as `.tar.gz` archive

## Skills Demonstrated
- Python packaging (setuptools, pip)
- REST API design and implementation
- Docker containerization (multi-stage builds)
- ML model deployment best practices
- Production Python (Gunicorn, input validation)

## Category
`AI/ML` · `DevOps` · `API Design` · `Python`

## Status
Complete

## Complexity
⭐⭐⭐ Intermediate

## Links
- GitHub: https://github.com/yanimohellebi26/question2_project
