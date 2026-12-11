# Dockerfile — Flask API serving ml_model_package through Gunicorn

# Slim official Python image (security-supported version)
FROM python:3.12-slim

# Unbuffered output (logs go straight to `docker logs`), no .pyc files
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# --- Install API dependencies (Flask, Gunicorn) first to benefit from layer caching ---
COPY requirements.txt .
RUN pip install -r requirements.txt

# --- Install the local package (numpy, scikit-learn come from setup.py install_requires) ---
COPY setup.py .
COPY ./src ./src
RUN pip install .

# --- Copy the Flask application ---
COPY app.py .

# Run as an unprivileged user
RUN useradd --create-home --uid 1000 appuser
USER appuser

EXPOSE 5000

# Gunicorn with 2 worker processes: 'app:app' = Flask instance `app` in app.py
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
