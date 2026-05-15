# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set environment variables to prevent Python from writing .pyc files
# and to ensure stdout/stderr are unbuffered
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory in the container
WORKDIR /app

# Copy just the requirements first to leverage Docker cache
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
# We only copy the essentials needed to run the app, not the raw dataset or training scripts
COPY main.py features.py ./
COPY DecisionTree.pickle RandomForest.pickle ./
COPY templates/ templates/
COPY static/ static/

# Expose the port the app runs on
EXPOSE 5001

# Run the Flask application
# (For a true production environment later, you would swap this to gunicorn)
CMD ["python", "main.py"]
