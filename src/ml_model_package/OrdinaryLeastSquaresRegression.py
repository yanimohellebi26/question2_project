import numpy as np

class OrdinaryLeastSquaresRegression:
    """
    Placeholder class for OrdinaryLeastSquaresRegression.
    Mimics the interface needed by builder.py but doesn't perform real OLS.
    """
    def __init__(self):
        """Initializes the placeholder model."""
        self.coefs_ = None # Will store dummy coefficients
        self.intercept_ = 0.0 # Placeholder intercept
        print("Initialized Placeholder OrdinaryLeastSquaresRegression")

    def fit(self, X, y):
        """
        Placeholder fit method.
        Sets dummy coefficients based on the number of features.
        """
        print("Running Placeholder OLS fit method...")
        n_features = X.shape[1]
        # Create dummy coefficients (e.g., array of ones)
        self.coefs_ = np.ones(n_features)
        # Create a dummy intercept
        self.intercept_ = np.mean(y) if len(y) > 0 else 0
        print(f"Placeholder fit complete. Found {n_features} features.")
        # Important: fit method should return self
        return self

    def predict(self, X):
        """
        Placeholder predict method.
        Returns dummy predictions (e.g., array of zeros).
        """
        print("Running Placeholder OLS predict method...")
        n_samples = X.shape[0]
        if self.coefs_ is None:
            raise Exception("Model not fitted yet!")

        # Return dummy predictions (e.g., just the intercept value or zeros)
        # predictions = np.zeros(n_samples)
        # Or a slightly more complex dummy prediction:
        predictions = X @ self.coefs_ + self.intercept_ # Still dummy if coefs_ are dummy

        print(f"Returning {n_samples} dummy predictions.")
        return predictions

    @property
    def coef_(self):
      return self.coefs_