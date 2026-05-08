from typing import Tuple
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import xgboost as xgb


def train_linear(X, y):
    m = LinearRegression()
    m.fit(X, y)
    return m


def train_rf(X, y):
    m = RandomForestRegressor(n_estimators=100, random_state=42)
    m.fit(X, y)
    return m


def train_xgb(X, y):
    dtrain = xgb.DMatrix(X, label=y)
    params = {"objective": "reg:squarederror", "verbosity": 0}
    model = xgb.train(params, dtrain, num_boost_round=50)
    return model
