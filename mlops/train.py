import logging
import os
import random

import mlflow
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main() -> None:
    """
    Trains a dummy Machine Learning model and tracks it using MLflow.
    """
    logger.info("Starting Model Training Pipeline...")
    
    # Configure MLflow tracking URI (points to the container network)
    mlflow_tracking_uri = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5001")
    mlflow.set_tracking_uri(mlflow_tracking_uri)
    
    experiment_name = "dummy_model_experiment"
    mlflow.set_experiment(experiment_name)

    # Generate Dummy Data
    logger.info("Generating dummy dataset...")
    X = np.random.rand(100, 1) * 10
    y = 2.5 * X + np.random.randn(100, 1) * 2
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Start MLflow run
    with mlflow.start_run():
        logger.info("Training Linear Regression model...")
        model = LinearRegression()
        model.fit(X_train, y_train)

        # Evaluate model
        predictions = model.predict(X_test)
        mse = mean_squared_error(y_test, predictions)
        
        logger.info(f"Model MSE: {mse:.4f}")

        # Log parameters and metrics
        mlflow.log_param("model_type", "LinearRegression")
        mlflow.log_param("test_size", 0.2)
        mlflow.log_metric("mse", mse)

        # Log the model
        mlflow.sklearn.log_model(model, "model")
        
        logger.info("Model saved and logged to MLflow successfully.")

if __name__ == "__main__":
    main()
