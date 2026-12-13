"""Shared feature contract and dataset helpers for the Happiness UI.

The eight inputs match the baseline_models.ipynb feature list in main.
Do not add engineered rolling features without agreement with the model team:
a single hypothetical country snapshot cannot supply its historical time series.
"""
from __future__ import annotations

from collections import OrderedDict
from pathlib import Path
import math

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "dataset_v4.csv"

# Preserve this order when passing data to the model team.
INDICATORS = OrderedDict([
    ("inflation_rate", {
        "label": "Inflation rate", "unit": "% per year", "default": 3.5,
        "min": -100.0, "max": 1000.0, "step": 0.5, "format": "%.2f",
        "help": "Annual change in consumer prices. Negative numbers represent deflation.",
    }),
    ("birth_rate", {
        "label": "Crude birth rate", "unit": "births per 1,000 people", "default": 17.0,
        "min": 0.0, "max": 100.0, "step": 0.5, "format": "%.2f",
        "help": "Number of live births per 1,000 people in one year.",
    }),
    ("unemployment_rate", {
        "label": "Unemployment rate", "unit": "% of labor force", "default": 5.0,
        "min": 0.0, "max": 100.0, "step": 0.5, "format": "%.2f",
        "help": "Share of the labor force without work and seeking employment.",
    }),
    ("gdp_per_capita", {
        "label": "GDP per capita (PPP)", "unit": "current international $", "default": 15000.0,
        "min": 100.0, "max": 1000000.0, "step": 500.0, "format": "%.2f",
        "help": "Purchasing-power-adjusted GDP per person; not nominal USD. Must be above 0 because the model uses its logarithm.",
    }),
    ("urban_population", {
        "label": "Urban population", "unit": "% of total population", "default": 60.0,
        "min": 0.0, "max": 100.0, "step": 1.0, "format": "%.2f",
        "help": "Share of the country's population living in urban areas.",
    }),
    ("life_expectancy", {
        "label": "Life expectancy at birth", "unit": "years", "default": 73.0,
        "min": 0.0, "max": 120.0, "step": 0.5, "format": "%.2f",
        "help": "Life expectancy at birth, expressed in years.",
    }),
    ("population_growth", {
        "label": "Population growth", "unit": "% per year", "default": 1.0,
        "min": -30.0, "max": 40.0, "step": 0.25, "format": "%.2f",
        "help": "Annual percentage growth of the total population; can be negative.",
    }),
    ("exchange_rate", {
        "label": "Official exchange rate", "unit": "local currency units per US$", "default": 18.0,
        "min": 0.0, "max": 1000000.0, "step": 1.0, "format": "%.3f",
        "help": "Local currency units for one US dollar. Not directly comparable across countries; discuss with model team.",
    }),
])
FEATURE_COLUMNS = list(INDICATORS.keys())
# The final model (Performance_model.ipynb) uses 7 of the 8 raw indicators.
# Exchange rate is left out because its scale depends on each country's currency.
MODEL_FORM_COLUMNS = [name for name in FEATURE_COLUMNS if name != "exchange_rate"]
CLASS_LABELS = ("Low", "Moderate", "High")


def happiness_band(score: float) -> str:
    """Baseline notebook labels: <=5 Low, >5 to <=6 Moderate, >6 High."""
    if pd.isna(score):
        return "Unavailable"
    if score <= 5:
        return "Low"
    if score <= 6:
        return "Moderate"
    return "High"


def read_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the exact versioned data and fail clearly if required fields are absent."""
    df = pd.read_csv(path)
    required = set(FEATURE_COLUMNS + ["country", "country_id", "year", "region", "happiness_index"])
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")
    df["happiness_band"] = df["happiness_index"].map(happiness_band)
    return df


def feature_defaults(df: pd.DataFrame | None = None) -> dict[str, float]:
    """Use documented defaults unless a dataset has an available median."""
    result = {}
    for name, info in INDICATORS.items():
        raw_default = info["default"]
        if df is not None and name in df.columns:
            median = df[name].median()
            if pd.notna(median) and math.isfinite(float(median)):
                raw_default = float(median)
        result[name] = float(raw_default)
    return result


def build_feature_row(inputs: dict[str, float]) -> pd.DataFrame:
    """One-row, correctly ordered numeric input frame for a raw-eight-feature model."""
    missing = set(FEATURE_COLUMNS) - set(inputs)
    if missing:
        raise ValueError(f"Missing model input(s): {', '.join(sorted(missing))}")
    values = {feature: float(inputs[feature]) for feature in FEATURE_COLUMNS}
    if not all(math.isfinite(v) for v in values.values()):
        raise ValueError("All input values must be finite numbers")
    return pd.DataFrame([values], columns=FEATURE_COLUMNS)


def outside_training_range(inputs: dict[str, float], df: pd.DataFrame) -> list[str]:
    """Warn rather than silently constrain users to observed training data."""
    warnings = []
    for feature, value in inputs.items():
        series = df[feature].dropna()
        if series.empty:
            continue
        if value < series.min() or value > series.max():
            warnings.append(INDICATORS[feature]["label"])
    return warnings
