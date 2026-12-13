"""Loads the saved classifier and turns form inputs into a prediction.

The model (models/best_model.joblib) was trained in notebooks/Performance_model.ipynb
on 7 features, two of them log-transformed. This module rebuilds exactly those
features from the raw values a user types in, so the UI never has to know about
the transformations.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "best_model.joblib"
INFO_PATH = ROOT / "models" / "model_info.json"

# Raw inputs the model needs, before the log transforms.
RAW_MODEL_INPUTS = ["gdp_per_capita", "life_expectancy", "birth_rate", "urban_population",
                    "population_growth", "inflation_rate", "unemployment_rate"]


def signed_log1p(value: float) -> float:
    """Same transform used to build inflation_log in dataset_v4.csv.

    sign(x) * log(1 + |x|) keeps deflation (negative inflation) valid.
    """
    return math.copysign(math.log1p(abs(value)), value)


def load_model():
    """Return (pipeline, info) or raise FileNotFoundError if the files are missing."""
    if not MODEL_PATH.exists() or not INFO_PATH.exists():
        raise FileNotFoundError(
            "models/best_model.joblib or models/model_info.json is missing. "
            "Run notebooks/Performance_model.ipynb to create them."
        )
    model = joblib.load(MODEL_PATH)
    info = json.loads(INFO_PATH.read_text())
    return model, info


def build_model_row(raw: dict[str, float], feature_order: list[str]) -> pd.DataFrame:
    """Convert raw indicator values into the model's feature row, in training order."""
    missing = [name for name in RAW_MODEL_INPUTS if name not in raw]
    if missing:
        raise ValueError(f"Missing model input(s): {', '.join(missing)}")
    if raw["gdp_per_capita"] <= 0:
        raise ValueError("GDP per capita must be greater than 0.")

    derived = {
        "gdp_pc_log": math.log(raw["gdp_per_capita"]),
        "inflation_log": signed_log1p(raw["inflation_rate"]),
        "life_expectancy": raw["life_expectancy"],
        "birth_rate": raw["birth_rate"],
        "urban_population": raw["urban_population"],
        "population_growth": raw["population_growth"],
        "unemployment_rate": raw["unemployment_rate"],
    }
    unknown = [name for name in feature_order if name not in derived]
    if unknown:
        raise ValueError(f"The saved model expects features this app cannot build: {', '.join(unknown)}")
    return pd.DataFrame([[derived[name] for name in feature_order]], columns=feature_order)


def predict(model, info: dict, raw: dict[str, float]) -> tuple[str, dict[str, float], pd.DataFrame]:
    """Return (predicted label, {label: probability}, feature row used)."""
    row = build_model_row(raw, info["features"])
    labels = {int(k): v for k, v in info["class_labels"].items()}
    predicted = labels[int(model.predict(row)[0])]
    probabilities = {}
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(row)[0]
        probabilities = {labels[int(c)]: float(p) for c, p in zip(model.classes_, proba)}
    return predicted, probabilities, row
