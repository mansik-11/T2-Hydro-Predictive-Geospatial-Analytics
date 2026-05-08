from typing import Tuple
import numpy as np


def create_sequences(X: np.ndarray, seq_len: int) -> Tuple[np.ndarray, np.ndarray]:
    """Create rolling sequences for time-series forecasting."""
    n = len(X)
    Xs = []
    ys = []
    for i in range(n - seq_len):
        Xs.append(X[i : i + seq_len])
        ys.append(X[i + seq_len])
    return np.array(Xs), np.array(ys)
