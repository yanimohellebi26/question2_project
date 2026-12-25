# Packaging Python, API REST Flask et Docker

[![CI](https://github.com/yanimohellebi26/question2_project/actions/workflows/ci.yml/badge.svg)](https://github.com/yanimohellebi26/question2_project/actions/workflows/ci.yml)
> **In English.** A small machine learning pipeline turned into a service: a pip-installable Python package, a Flask API and a Docker image. One command starts it: `docker build -t ml-api . && docker run -p 5000:5000 ml-api`. 47 tests run on Python 3.10 to 3.13, and the CI builds the image, starts it and calls the API. The data are synthetic and each call trains a new model, so this shows packaging and deployment, not modelling.

![Python 3.10–3.13](https://img.shields.io/badge/python-3.10%E2%80%933.13-blue)
[![Licence MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)

Un petit pipeline de machine learning transformé en service : un **paquet Python installable** (`ml_model_package`), exposé par une **API REST Flask** servie par **Gunicorn**, et **conteneurisé avec Docker**.

Le projet répond à un exercice de cours (« Question 2 ») : partir d'un script d'apprentissage et l'amener jusqu'à un service déployable, en appliquant les bases du MLOps (paquet versionné, API, image Docker).

![Architecture : un client appelle Gunicorn et Flask dans un conteneur Docker, qui exécutent le pipeline generate, statistics, learn, predict du paquet ml_model_package](docs/architecture.png)

## Fonctionnalités

- Paquet installable `ml_model_package` (`setup.py`, disposition `src/`, distribution source `.tar.gz`).
- Pipeline `builder` : génération d'un jeu de données synthétique (scikit-learn), statistiques descriptives, apprentissage d'un modèle linéaire, prédiction sur de nouvelles données.
- Trois problèmes :

  | `problem` | Modèle | Erreur renvoyée |
  |---|---|---|
  | `classification` | `LinearDiscriminantAnalysis` (scikit-learn) | exactitude (accuracy) |
  | `regression` | `LinearRegression` (scikit-learn) | erreur quadratique moyenne (MSE) |
  | `ordinaryleastsquaresregression` | `OrdinaryLeastSquaresRegression`, moindres carrés écrits en NumPy (`numpy.linalg.lstsq`) | MSE |

- API Flask : validation des paramètres (bornes, type de problème), réponses JSON, graine aléatoire optionnelle pour des résultats reproductibles.
- Image Docker : Python 3.12 slim, utilisateur non root, Gunicorn avec 2 workers.

## Structure

```
├── app.py                         # API Flask (routes, validation des paramètres)
├── src/ml_model_package/
│   ├── builder.py                 # Pipeline : generate, statistics, learn, predict
│   └── OrdinaryLeastSquaresRegression.py  # Régression OLS en NumPy
├── setup.py                       # Métadonnées et dépendances du paquet
├── requirements.txt               # Dépendances de l'API (Flask, Gunicorn)
├── tests/                         # Tests pytest (OLS, pipeline, API)
├── docs/                          # Schéma d'architecture et son script (Pillow)
├── Dockerfile                     # Image de l'API
└── .dockerignore
```

## Installation du paquet

```bash
pip install .                      # installation depuis les sources
# ou construire puis installer l'archive distribuable
pip install build && python -m build --sdist   # produit dist/ml_model_package-0.2.0.tar.gz
pip install dist/ml_model_package-0.2.0.tar.gz
```

Utilisation directe :

```python
from ml_model_package import builder

X, y = builder.generate("regression", n_samples=200, n_features=5, random_state=0)
stats = builder.statistics(X, y)
model, mse = builder.learn("ordinaryleastsquaresregression", X, y, random_state=0)
predictions = builder.predict(model, "ordinaryleastsquaresregression")
```

`python -m ml_model_package.builder` exécute la démonstration sur les trois problèmes.

## Lancer l'API en local

```bash
pip install -r requirements.txt
pip install -e .
gunicorn --bind 127.0.0.1:5000 app:app    # ou : python app.py (serveur de développement)
```

L'API écoute sur [http://localhost:5000](http://localhost:5000). `python app.py` lit `HOST`, `PORT` et `FLASK_DEBUG=1` (mode debug désactivé par défaut).

## Avec Docker

```bash
docker build -t ml-api .
docker run --rm -p 5000:5000 ml-api
```

## Routes

| Méthode | Route | Rôle |
|---|---|---|
| GET | `/` | message d'accueil |
| GET | `/functions` | liste des fonctions du pipeline |
| GET | `/process` | pipeline complet ; paramètres `problem`, `n_samples`, `n_features`, `seed` |
| GET | `/classification/process` | `/process` avec `problem=classification` |
| GET | `/regression/process` | `/process` avec `problem=regression` |

Paramètres : `n_samples` entre 10 et 10 000 (100 par défaut), `n_features` entre 1 et 100 (5 par défaut, au moins 4 pour la classification), `seed` entier optionnel entre 0 et 4 294 967 294. Une valeur hors bornes ou mal formée (`n_samples=abc`, `seed=1.5`) renvoie une erreur 400 qui nomme le paramètre.

Exemple (réponse abrégée, obtenue avec scikit-learn 1.7) :

```bash
curl "http://localhost:5000/process?problem=regression&n_samples=100&n_features=3&seed=42"
```

```json
{
  "input_parameters": {"n_features": 3, "n_samples": 100, "problem": "regression", "seed": 42},
  "model_error": 132.38,
  "predictions_on_new_data": [17.76, 28.79, 159.51, -17.27, -47.76, -42.24, 4.97, 84.5, 17.02, -16.81],
  "statistics": {
    "correlations": {"feature_0": 0.151, "feature_1": 0.931, "feature_2": 0.085},
    "mean_features": {"feature_0": 0.092, "feature_1": 0.075, "feature_2": -0.183},
    "std_features": {"feature_0": 0.821, "feature_1": 1.107, "feature_2": 0.974},
    "mean_target": 5.94,
    "std_target": 82.55
  }
}
```

Les données sont synthétiques et régénérées à chaque appel : `model_error` mesure le modèle sur un tiers des données tenu à l'écart de l'apprentissage, et les prédictions portent sur dix nouveaux points tirés du même générateur.

## Tests

```bash
pip install -r requirements.txt -e . pytest
pytest
```

47 tests de non-régression (`tests/`) : la régression OLS retrouve les coefficients exacts sur des données sans bruit et coïncide avec `LinearRegression` de scikit-learn, les statistiques sont sérialisables en JSON, le pipeline fonctionne pour les trois problèmes, et l'API renvoie 200 sur chaque route et 400 sur des paramètres invalides.

L'intégration continue (`.github/workflows/ci.yml`) lance `ruff check` (version figée), les tests sous Python 3.10, 3.11, 3.12 et 3.13, construit l'archive source, puis construit l'image Docker, démarre le conteneur et appelle l'API.

## Montée en charge (question Q2.4)

L'apprentissage s'exécute dans la requête : un appel lourd bloque son worker. Trois réponses, de la plus simple à la plus robuste :

1. **Plusieurs workers WSGI** : Gunicorn lance plusieurs processus (`--workers`, ici 2) ou threads, qui traitent des requêtes en parallèle.
2. **Framework asynchrone** (FastAPI, `asyncio`, ou routes `async` de Flask) : utile quand les requêtes attendent des entrées-sorties ; n'accélère pas un calcul lié au processeur.
3. **File de tâches** (Celery avec Redis ou RabbitMQ) : l'API enregistre la tâche et renvoie un identifiant, des workers séparés exécutent `learn` et `predict` en arrière-plan.

## Limites

- Pas d'authentification ni de limitation de débit : à placer derrière un reverse proxy avant toute exposition publique.
- Les modèles ne sont pas persistés : chaque appel ré-entraîne sur de nouvelles données synthétiques.

## Technologies

`Python` · `Flask` · `Gunicorn` · `Docker` · `scikit-learn` · `NumPy` · `setuptools`

## Licence

MIT, voir [LICENSE](LICENSE).

---

<details>
<summary>Journal de réalisation de l'exercice (Kanban d'origine, en anglais)</summary>

Ce suivi date de la première version (0.1.0). Depuis : import relatif corrigé dans le paquet, OLS réellement implémentée (c'était un substitut), statistiques rendues sérialisables en JSON, image passée de Python 3.9 à 3.12.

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

</details>
