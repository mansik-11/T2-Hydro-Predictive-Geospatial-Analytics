"""Forecasting service: provides future drought trends and climate risk."""
from typing import Any, Dict
import numpy as np


class ForecastingService:
    def __init__(self):
        pass

    def forecast(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        try:
            horizon = int(payload.get("horizon", 12))
        except Exception:
            raise ValueError("Invalid 'horizon' value; must be an integer")

        if horizon <= 0 or horizon > 120:
            raise ValueError("'horizon' must be between 1 and 120 months")

        # simple synthetic forecast (sinusoidal + trend)
        base = float(payload.get("base", 0.3))
        idx = np.arange(horizon)
        trend = 0.01 * idx
        seasonal = 0.1 * np.sin(2 * np.pi * idx / 12)

        probs = np.clip(base + trend + seasonal, 0, 1).tolist()
        # provide optional dates for consumer convenience (ISO format)
        from datetime import datetime
        from dateutil.relativedelta import relativedelta

        start = datetime.utcnow()
        dates = [(start + relativedelta(months=int(i))).date().isoformat() for i in idx]

        return {"horizon": horizon, "drought_probability_series": probs, "dates": dates}
