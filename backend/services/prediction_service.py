"""Prediction service: loads models and returns drought predictions."""
from typing import Any, Dict
import os
import json
import numpy as np


class PredictionService:
    def __init__(self):
        # In a real deployment load persisted models here.
        self.model_path = os.path.join(os.path.dirname(__file__), "..", "saved_models")

    def predict(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # payload expected to contain the features or region + date range
        # For scaffold, return a fake but realistic structure
        features = payload.get("features")

        if not features or not isinstance(features, dict):
            raise ValueError("Missing or invalid 'features' in payload; expected a JSON object of numeric features")

        try:
            vals = [float(v) for v in features.values()]
        except Exception:
            raise ValueError("All feature values must be numeric")

        if len(vals) == 0:
            raise ValueError("At least one feature is required")

        arr = np.array(vals, dtype=float)
        mean = float(arr.mean())
        score = float(np.clip(mean / (mean + 1), 0, 1))

        severity = "No Drought"
        if score > 0.7:
            severity = "Severe Drought"
        elif score > 0.4:
            severity = "Mild Drought"

        return {
            "drought_probability": score,
            "drought_severity": severity,
            "confidence": 0.9,
        }
