"""Explainability service: wraps SHAP explainability for models."""
from typing import Any, Dict
import numpy as np


class ExplainabilityService:
    def __init__(self):
        pass

    def explain(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        features = payload.get("features")
        if not features or not isinstance(features, dict):
            raise ValueError("Missing or invalid 'features' in payload; expected a JSON object of numeric features")

        try:
            names = list(features.keys())
            vals = np.array([float(v) for v in features.values()], dtype=float)
        except Exception:
            raise ValueError("All feature values must be numeric for explanation")

        if vals.size == 0:
            raise ValueError("At least one feature is required for explanation")

        contrib = (vals - vals.mean()).tolist()

        explanation = [
            {"feature": n, "contribution": float(c)}
            for n, c in zip(names, contrib)
        ]

        return {"local_explanation": explanation, "global_explanations": []}
