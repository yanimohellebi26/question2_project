# Dockerfile

# --- Base Stage ---
# Use an official Python runtime as a parent image
# Using a specific version like 3.9 is good practice. Slim reduces image size.
FROM python:3.9-slim

# Set environment variables
# Ensures Python output is sent straight to the terminal without buffering
ENV PYTHONUNBUFFERED=1

# Set the working directory in the container
WORKDIR /app

# --- Install Dependencies ---
# Upgrade pip first
RUN pip install --upgrade pip

# Copy the API requirements file first
COPY requirements.txt .

# Install API dependencies (Flask, gunicorn, etc.) specified in requirements.txt
# Using --no-cache-dir reduces layer size
RUN pip install --no-cache-dir -r requirements.txt

# Copy your local package source code and setup file
# Copies the entire 'src' directory into the container's '/app/src'
COPY ./src ./src
COPY setup.py .

# Install  package ('ml_model_package') and its dependencies
# (numpy, scikit-learn, etc.) defined in setup.py install_requires
# The '.' tells pip to look for setup.py in the current WORKDIR (/app)
RUN pip install --no-cache-dir .

# --- Copy Application Code ---
# Copy the Flask application script into the working directory
COPY app.py .

# --- Runtime Configuration ---
# Expose the port the app runs on (Gunicorn will bind to this port)
EXPOSE 5000

# Define the command to run the application using Gunicorn
# 'app:app' means: in the file 'app.py', find the Flask instance named 'app'
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]