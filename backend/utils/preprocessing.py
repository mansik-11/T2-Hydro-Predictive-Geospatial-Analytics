"""Preprocessing and NASA POWER data helper functions."""
from typing import Optional
import os
import numpy as np
import pandas as pd


NASA_PARAMS = "PRECTOTCORR,T2M,RH2M,WS2M,ALLSKY_SFC_SW_DWN"


def download_nasa_power(lat: float, lon: float, start_year: int, end_year: int) -> Optional[pd.DataFrame]:
    try:
        import requests
    except Exception:
        return None

    url = (
        f"https://power.larc.nasa.gov/api/temporal/monthly/point"
        f"?parameters={NASA_PARAMS}&community=AG"
        f"&longitude={lon}&latitude={lat}"
        f"&start={start_year}01&end={end_year}12&format=JSON"
    )

    try:
        resp = requests.get(url, timeout=30, headers={"User-Agent": "t2-hydro/1.0"})
        resp.raise_for_status()
        raw = resp.json()
        data = raw["properties"]["parameter"]
        rows = []
        for year in range(start_year, end_year + 1):
            for month in range(1, 13):
                key = f"{year}{month:02d}"
                rows.append({
                    "date": pd.Timestamp(f"{year}-{month:02d}-01"),
                    "precip": data["PRECTOTCORR"].get(key, np.nan),
                    "temp": data["T2M"].get(key, np.nan),
                    "humidity": data["RH2M"].get(key, np.nan),
                    "wind": data["WS2M"].get(key, np.nan),
                    "solar": data["ALLSKY_SFC_SW_DWN"].get(key, np.nan),
                })

        df = pd.DataFrame(rows)
        df = df.replace(-999.0, np.nan)
        return df
    except Exception:
        return None
