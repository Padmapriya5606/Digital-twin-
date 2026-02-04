import os
import sys
import joblib
import pandas as pd

# Add project root to path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

from config.ml_config import RF_MODEL_PATH


def predict_congestion(metrics: dict):
    """
    Predict congestion level using trained Random Forest model.
    """

    if not os.path.exists(RF_MODEL_PATH):
        raise FileNotFoundError("Random Forest model not found")

    model = joblib.load(RF_MODEL_PATH)

    # Create DataFrame with feature names (fixes warning)
    X = pd.DataFrame([{
        "users": metrics["active_users"],
        "bandwidth_usage": metrics["bandwidth_usage"],
        "delay_ms": metrics["delay_ms"],
        "packet_loss": metrics["packet_loss_percent"]
    }])

    prediction = model.predict(X)[0]

    return prediction
