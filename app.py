"""Flask REST API exposing the ``ml_model_package`` pipeline."""
import logging
import os
import re

from flask import Flask, jsonify, request

from ml_model_package import builder

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)

# Initialize Flask application
app = Flask(__name__)

# List of main functions (for the /functions route)
AVAILABLE_FUNCTIONS = ['generate', 'learn', 'predict', 'statistics']
VALID_PROBLEMS = list(builder.PROBLEMS)

# Input bounds: keep requests cheap enough for a small server
MIN_SAMPLES, MAX_SAMPLES = 10, 10_000
MAX_FEATURES = 100
# make_classification needs n_informative (2) + n_redundant (2) <= n_features
MIN_FEATURES = {"classification": 4}
# NumPy seeds stop at 2**32 - 1, and predict() uses seed + 1
MAX_SEED = 2**32 - 2


def _int_arg(name, default):
    """Return the query parameter as an int, or ``default`` if absent. Raises ValueError if malformed.

    ``request.args.get(..., type=int)`` would silently fall back to the default instead.
    """
    raw = request.args.get(name)
    if raw is None:
        return default
    # At most 18 digits: far beyond every bound, and int() is never given a huge string
    if not re.fullmatch(r"-?[0-9]{1,18}", raw):
        raise ValueError(f"{name} must be an integer of at most 18 digits")
    return int(raw)


def _parse_params(problem):
    """Read and validate query parameters. Returns (params, None) or (None, error response)."""
    if problem not in VALID_PROBLEMS:
        return None, (jsonify({"error": f"Invalid problem type. Choose from: {VALID_PROBLEMS}"}), 400)
    try:
        n_samples = _int_arg('n_samples', 100)
        n_features = _int_arg('n_features', 5)
        seed = _int_arg('seed', None)
    except ValueError as exc:
        return None, (jsonify({"error": str(exc)}), 400)
    if not MIN_SAMPLES <= n_samples <= MAX_SAMPLES:
        return None, (jsonify({"error": f"n_samples must be between {MIN_SAMPLES} and {MAX_SAMPLES}"}), 400)
    min_features = MIN_FEATURES.get(problem, 1)
    if not min_features <= n_features <= MAX_FEATURES:
        return None, (jsonify({"error": f"n_features must be between {min_features} and {MAX_FEATURES} "
                                        f"for problem '{problem}'"}), 400)
    if seed is not None and not 0 <= seed <= MAX_SEED:
        return None, (jsonify({"error": f"seed must be between 0 and {MAX_SEED}"}), 400)
    return {"problem": problem, "n_samples": n_samples, "n_features": n_features, "seed": seed}, None


def _run_pipeline(problem):
    """Generate data, compute statistics, train a model and predict on new data."""
    params, error_response = _parse_params(problem)
    if error_response:
        return error_response

    try:
        logger.info("Processing request: %s", params)
        seed = params["seed"]
        X, y = builder.generate(problem, params["n_samples"], params["n_features"], random_state=seed)
        stats = builder.statistics(X, y)
        model, error = builder.learn(problem, X, y, random_state=seed)
        # Use a different seed for the "new" data so it is not the training set
        predictions = builder.predict(model, problem, random_state=None if seed is None else seed + 1)
    except Exception:
        logger.exception("Error while processing %s", params)
        return jsonify({"error": "An internal server error occurred"}), 500

    return jsonify({
        "input_parameters": params,
        "statistics": stats,
        "model_error": error,  # accuracy (classification) or MSE (regression)
        "predictions_on_new_data": predictions.tolist(),
    }), 200


# --- API Route Definitions ---

@app.route('/', methods=['GET'])
def home():
    """Simple welcome route."""
    return "Welcome to the ML Model API!"


@app.route('/functions', methods=['GET'])
def list_functions():
    """Returns the list of main implemented functions."""
    return jsonify(AVAILABLE_FUNCTIONS)


@app.route('/process', methods=['GET'])
def process_request():
    """
    Main route: generates data, trains a model, computes stats and returns results.
    Query parameters: problem, n_samples, n_features, seed (optional).
    Ex: /process?n_samples=150&n_features=4&problem=regression
    """
    problem = request.args.get('problem', default='classification', type=str).lower()
    return _run_pipeline(problem)


@app.route('/classification/process', methods=['GET'])
def process_classification():
    """Same as /process with problem=classification."""
    return _run_pipeline("classification")


@app.route('/regression/process', methods=['GET'])
def process_regression():
    """Same as /process with problem=regression."""
    return _run_pipeline("regression")


# --- Application Launch (development only; Docker uses Gunicorn) ---
if __name__ == '__main__':
    # Debug mode is opt-in: the Werkzeug debugger must never be exposed on 0.0.0.0
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(debug=debug, host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "5000")))
