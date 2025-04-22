import traceback # To display detailed errors in case of problems
import numpy as np 
from flask import Flask, request, jsonify
import ml_model_package.builder as builder
# Initialize Flask application
app = Flask(__name__)

# List of main functions (for the /functions route)
AVAILABLE_FUNCTIONS = ['generate', 'learn', 'predict', 'statistics']
VALID_PROBLEMS = ["classification", "regression", "ordinaryleastsquaresregression"]


# --- API Route Definitions ---

@app.route('/', methods=['GET'])
def home():
    """Simple welcome route."""
    return "Welcome to the ML Model API!"

@app.route('/functions', methods=['GET'])
def list_functions():
    """Returns the list of main implemented functions."""
    return jsonify(AVAILABLE_FUNCTIONS)

@app.route('/process', methods=['GET']) # GET with query parameters is simpler for this exercise
def process_request():
    """
    Main route: Generates data, trains a model, calculates stats, and returns results.
    Takes 'n_samples', 'n_features', and 'problem' as query parameters.
    Ex: /process?n_samples=150&n_features=4&problem=regression
    """
    try:
        # Get parameters from the request with default values and types
        n_samples = request.args.get('n_samples', default=100, type=int)
        n_features = request.args.get('n_features', default=5, type=int)
        problem = request.args.get('problem', default='classification', type=str).lower() # Convert to lowercase

        # Simple parameter validation
        if n_samples <= 0 or n_features <= 0:
            return jsonify({"error": "n_samples and n_features must be positive integers"}), 400
        if problem not in VALID_PROBLEMS:
             return jsonify({"error": f"Invalid problem type. Choose from: {VALID_PROBLEMS}"}), 400

        # Server-side log
        print(f"Processing request: problem='{problem}', n_samples={n_samples}, n_features={n_features}")

        # Call functions from the 'builder' package
        X, y = builder.generate(problem, n_samples, n_features)
        stats = builder.statistics(X, y) # Gets a dictionary of stats
        model, error = builder.learn(problem, X, y) # Gets the trained model and the error
        predictions = builder.predict(model, problem) # Gets the predictions (numpy array)

        # Prepare the JSON response
        response_data = {
            "input_parameters": {
                "problem": problem,
                "n_samples": n_samples,
                "n_features": n_features
            },
            "statistics": stats, # The dictionary returned by builder.statistics
            "model_error": error, # The error metric (accuracy or MSE)
            # IMPORTANT: Convert numpy array to list for JSON serialization
            "predictions_on_new_data": predictions.tolist()
        }

        # Return the JSON response with a success code (200 OK)
        return jsonify(response_data), 200

    except Exception as e:
        # In case of error during processing, return a 500 error
        print(f"ERROR in /process: {e}")
        print(traceback.format_exc()) # Displays the full error in the server console
        return jsonify({"error": "An internal server error occurred", "message": str(e)}), 500


@app.route('/classification/process', methods=['GET'])
def process_classification():
    """
    Specific route for classification.
    Takes 'n_samples' and 'n_features' as query parameters.
    """
    try:
        # Get parameters
        n_samples = request.args.get('n_samples', default=100, type=int)
        n_features = request.args.get('n_features', default=5, type=int)
        problem = "classification" # Fixed problem type

        if n_samples <= 0 or n_features <= 0:
            return jsonify({"error": "n_samples and n_features must be positive integers"}), 400

        # Server-side log
        print(f"Processing CLASSIFICATION request: n_samples={n_samples}, n_features={n_features}")

        # Call package functions
        X, y = builder.generate(problem, n_samples, n_features)
        stats = builder.statistics(X, y)
        model, error = builder.learn(problem, X, y)
        predictions = builder.predict(model, problem)

        # Prepare the response
        response_data = {
            "input_parameters": {
                "problem": problem,
                "n_samples": n_samples,
                "n_features": n_features
            },
            "statistics": stats,
            "model_error": error,
            "predictions_on_new_data": predictions.tolist()
        }
        return jsonify(response_data), 200

    except Exception as e:
        # Handle potential errors
        print(f"ERROR in /classification/process: {e}")
        print(traceback.format_exc())
        return jsonify({"error": "An internal server error occurred", "message": str(e)}), 500


@app.route('/regression/process', methods=['GET'])
def process_regression():
    """
    Specific route for regression (type 'regression' only).
    Takes 'n_samples' and 'n_features' as query parameters.
    """
    try:
        # Get parameters
        n_samples = request.args.get('n_samples', default=100, type=int)
        n_features = request.args.get('n_features', default=5, type=int)
        problem = "regression"

        if n_samples <= 0 or n_features <= 0:
            return jsonify({"error": "n_samples and n_features must be positive integers"}), 400

        # Server-side log
        print(f"Processing REGRESSION request: n_samples={n_samples}, n_features={n_features}")

        # Call package functions
        X, y = builder.generate(problem, n_samples, n_features)
        stats = builder.statistics(X, y)
        model, error = builder.learn(problem, X, y)
        predictions = builder.predict(model, problem)

        # Prepare the response
        response_data = {
            "input_parameters": {
                "problem": problem,
                "n_samples": n_samples,
                "n_features": n_features
            },
            "statistics": stats,
            "model_error": error,
            "predictions_on_new_data": predictions.tolist()
        }
        return jsonify(response_data), 200

    except Exception as e:
        # Handle potential errors
        print(f"ERROR in /regression/process: {e}")
        print(traceback.format_exc())
        return jsonify({"error": "An internal server error occurred", "message": str(e)}), 500


# --- Application Launch ---
if __name__ == '__main__':
    # host='0.0.0.0' makes the API accessible from outside the container/machine
    # debug=True enables Flask debug mode (auto-reload, detailed errors)
    # DO NOT USE debug=True in production!
    print("Starting Flask development server...")
    app.run(debug=True, host='0.0.0.0', port=5000)