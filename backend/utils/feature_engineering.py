"""Feature engineering helpers (derived from the notebook)."""
import numpy as np
import pandas as pd


def compute_spi(precip_series: pd.Series, window: int = 3) -> pd.Series:
    rolling = precip_series.rolling(window, min_periods=1).mean()
    return (rolling - rolling.mean()) / (rolling.std() + 1e-8)


def compute_ndvi_proxy(solar: pd.Series, precip: pd.Series) -> np.ndarray:
    solar_norm = (solar - solar.min()) / (solar.max() - solar.min() + 1e-8)
    precip_norm = (precip - precip.min()) / (precip.max() - precip.min() + 1e-8)
    return np.clip(0.6 * solar_norm + 0.4 * precip_norm, 0, 1)


def compute_ndwi_proxy(precip: pd.Series, temp: pd.Series) -> pd.Series:
    val = precip - temp
    return (val - val.mean()) / (val.std() + 1e-8)


def compute_drought_label(spi, temp, precip, ndwi, p25=None, drought_threshold=0.5):
    spi_score = np.clip(-spi / 2.5, 0, 1)
    temp_score = np.clip((temp - temp.mean()) / (2 * temp.std() + 1e-8), 0, 1)
    ndwi_score = np.clip(-ndwi / 2, 0, 1)
    if p25 is None:
        p25 = np.percentile(precip, 25)
    veg_score = np.clip(1 - precip / (p25 + 1e-8), 0, 1)
    risk = 0.35 * spi_score + 0.20 * temp_score + 0.25 * ndwi_score + 0.20 * veg_score
    return np.clip(risk, 0, 1), (risk >= drought_threshold).astype(int)


def build_features(df: pd.DataFrame, drought_threshold: float = 0.5) -> pd.DataFrame:
    df = df.copy()
    df["spi"] = compute_spi(df["precip"])
    df["ndvi"] = compute_ndvi_proxy(df["solar"], df["precip"])
    df["ndwi"] = compute_ndwi_proxy(df["precip"], df["temp"])
    df["drought_risk"], df["drought_label"] = compute_drought_label(
        df["spi"].values, df["temp"].values, df["precip"].values, df["ndwi"].values,
        drought_threshold=drought_threshold
    )
    df = df.fillna(0)
    return df
