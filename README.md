# Question 2 — Packaging, API REST & Docker

Projet Python illustrant les bonnes pratiques de **packaging Python**, exposition via une **API FastAPI**, et conteneurisation avec **Docker**.

## Fonctionnalités

- Package Python installable (`ml_model_package`) avec `setup.py`
- Régression linéaire personnalisée (`OrdinaryLeastSquaresRegression`)
- API REST avec **FastAPI** (`app.py`)
- Conteneurisation **Docker** complète

## Structure

```
├── app.py                            # API FastAPI
├── builder.py                        # Builder du modèle ML
├── OrdinaryLeastSquaresRegression.py # Implémentation régression OLS
├── setup.py                          # Configuration du package Python
├── requirements.txt                  # Dépendances
├── Dockerfile                        # Image Docker
└── ml_model_package-0.1.0.tar.gz     # Package distributable
```

## Installation du package

```bash
pip install ml_model_package-0.1.0.tar.gz
# ou
pip install -e .
```

## Lancer l'API

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

API disponible sur [http://localhost:8000/docs](http://localhost:8000/docs)

## Avec Docker

```bash
docker build -t question2-api .
docker run -p 8000:8000 question2-api
```

## Technologies

`Python` · `FastAPI` · `Docker` · `scikit-learn` · Packaging Python

---

## Suivi des tâches (Kanban)

### ✅ Done



### Phase 1: Create the Installable Python Package (Q2.1)

-   [x] **Task 1.1: Define Package Structure**
    -   [x] Decide on a package name (e.g., `ml_model_package`).
    -   [x] Create the directory structure (`src/ml_model_package/`).
    -   [x] Place the core logic from `question2.py` into a module within the package (e.g., `src/ml_model_package/builder.py`).
    -   [x] Create `src/ml_model_package/__init__.py`.
    -   [x] Create/Place `src/ml_model_package/OrdinaryLeastSquaresRegression.py` (with placeholder content).
    > **Remarks:** Structure is correct (`src/ml_model_package/`). Includes `builder.py` and `OrdinaryLeastSquaresRegression.py`.

-   [x] **Task 1.2: Create `setup.py`**
    -   [x] Define package metadata (name=`ml_model_package`, version='0.1.0', author, description).
    -   [x] Specify package location (`package_dir={'': 'src'}, packages=find_packages(where='src')`).
    -   [x] List necessary dependencies (`install_requires=['numpy', 'scikit-learn', 'matplotlib', 'plotly']`).
    -   [x] Set `python_requires`.
    > **Remarks:** `setup.py` created with necessary configuration and dependencies for the package.

-   [x] **Task 1.3: Build the Source Distribution Archive**
    -   [x] Run `python setup.py sdist` (or `python -m build`).
    -   [x] Verified `.tar.gz` file created in `dist/` (re-built after adding OLS content).
    > **Remarks:** Archive `ml_model_package-0.1.0.tar.gz` generated successfully.

-   [x] **Task 1.4: Test Local Installation**
    -   [x] Create and activate a *separate* test virtual environment (`test_install_venv`).
    -   [x] Run `pip install ./question2_project/dist/ml_model_package-0.1.0.tar.gz`.
    -   [x] Open Python interpreter and successfully `import ml_model_package.builder`.
    -   [x] Uninstall it (`pip uninstall ml_model_package`).
    -   [x] Deactivate and remove `test_install_venv`.
    > **Remarks:** Installation from archive confirmed working after fixing the OLS import issue.

### Phase 2: Develop the Flask API (Q2.2)

-   [x] **Task 2.1: Set Up Flask Environment**
    -   [x] `app.py` created.
    -   [x] `requirements.txt` created (with `Flask`, `gunicorn`).
    -   [x] Virtual environment `venv` created and activated.
    -   [x] Dependencies installed: `pip install -r requirements.txt`.
    > **Remarks:** Flask environment ready with Flask and Gunicorn installed.

-   [x] **Task 2.2: Install and Import the ML Package**
    -   [x] In the activated `venv`, installed package using `pip install -e .`.
    -   [x] `app.py` includes `import ml_model_package.builder as builder`.
    > **Remarks:** Local package is installed in editable mode within the Flask venv. Import should work.

-   [x] **Task 2.3: Implement API Routes in `app.py`**
    -   [x] Flask app initialized: `app = Flask(__name__)`.
    -   [x] `/` route implemented.
    -   [x] `/functions` route implemented.
    -   [x] `/process` route implemented (GET, `request.args`, calls builder, returns JSON).
    -   [x] `/classification/process` route implemented.
    -   [x] `/regression/process` route implemented.
    -   [x] Basic error handling (`try...except`) and JSON conversion included.
    > **Remarks:** All required API routes are present in `app.py` based on the provided code.

-   [x] **Task 2.4: Test API Locally**
    -   [x] Activate `venv`.
    -   [x] Run `flask run`. (Initial `ModuleNotFoundError` for numpy resolved by activating venv/reinstalling).
    -   [x] Tested endpoints (e.g., `/`, `/process?n_samples=...`) using `curl` or browser.
    > **Remarks:** API runs locally and responds correctly.

### Phase 3: Dockerize the Flask API (Q2.3)

-   [x] **Task 3.1: Write the `Dockerfile`**
    -   [x] Chose base image (`python:3.9-slim`).
    -   [x] Set `WORKDIR /app`.
    -   [x] Copied/Installed `requirements.txt`.
    -   [x] Copied package source (`src/`, `setup.py`) and installed using `pip install .`.
    -   [x] Copied `app.py`.
    -   [x] Exposed port `5000`.
    -   [x] Set `CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]`.
    > **Remarks:** `Dockerfile` created with instructions to build the image using source installation and Gunicorn.

---

## ⏳ In Progress

-   [X] **Task 3.2: Build the Docker Image**
    -   [X] Run `docker build -t ml_api_service:latest .` from the project root.
    -   [X] Verify image is created (`docker images`).
    > **Remarks:** Currently fixing the `docker build` command error (missing context `.`). Need to re-run the corrected command.

## 📋 To Do

### Phase 3: Dockerize the Flask API (Q2.3) - Suite

-   [X] **Task 3.3: Run the Docker Container**
    -   [X] Run `docker run -p [HOST_PORT]:5000 --name ml_api_instance ml_api_service:latest` (e.g., `5001:5000`).
    -   [X] Check container logs if needed (`docker logs ml_api_instance`).
    > **Remarks:** Choose a host port  5001 different from the default Flask port (5000) if it's still in use locally.

-   [X] **Task 3.4: Test the Containerized API**
    -   [X] Use `curl` or Postman to hit endpoints on `http://localhost:[HOST_PORT]`.
    -   [X] Test `/`, `/functions`, `/process`, etc.
    > **Remarks:** Need to confirm the API works correctly inside the isolated container.

### Phase 4: Asynchronous Considerations & Finalization (Q2.4 & Wrap-up)

-   [X] **Task 4.1: Research and Document Asynchronous Solutions (Q2.4)**
    -   [X] Identify WSGI servers for concurrency (Gunicorn workers/threads).
    -   [X] Identify async frameworks (FastAPI) and Python's `asyncio`.
    -   [X] Briefly explain *why* each helps handle multiple requests or long tasks.
    > **Remarks:** Okay, for this theoretical part (Q2.4), I need to document my understanding of how to handle many concurrent accesses, especially since my `builder.learn` or `builder.predict` functions could be slow. My research identifies three main strategies I need to explain:
    > **1. WSGI Server Concurrency:** I already included `Gunicorn` in my `requirements.txt` and `Dockerfile`. I understand that by configuring it with multiple *workers* (`--workers`) or *threads*, it can handle more requests simultaneously than the basic Flask development server, processing them in parallel (workers) or concurrently (threads). This is a good first step to increase general capacity.
    > **2. Asynchronous Frameworks:** I've identified tools like `FastAPI`, which use Python's `asyncio`. I see they are very efficient if requests involve a lot of waiting (I/O bound), because they use `async/await` to avoid blocking during those waits. Flask also supports `async` routes. Using this approach would require modifying my `app.py` structure.
    > **3. Task Queues:** For the potentially long-running tasks from my `builder.py` (like training or complex predictions), `Celery` (with a *broker* like Redis or RabbitMQ) seems like the most robust solution. My API (`app.py`) would quickly add a task to the queue, return an ID to the client, and separate 'worker' processes would execute the real task (`builder.learn`, `builder.predict`) in the background. This would keep the API very responsive but adds complexity (broker, workers, result handling).
    > Gunicorn adds raw parallelism/concurrency, Async avoids I/O blocking, and Task Queues offload long tasks entirely. I will document these points as my answer to Q2.4.
---