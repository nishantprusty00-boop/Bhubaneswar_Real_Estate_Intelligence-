"""Scoring and normalisation logic for locality rankings."""

import pandas as pd

WEIGHTS = {
    "N_Appreciation": 0.25,
    "N_Affordability": 0.20,
    "N_Infrastructure": 0.20,
    "N_Price_Value": 0.15,
    "N_Demand": 0.10,
    "N_Future_Dev": 0.10,
}

SCENARIOS = {
    "Balanced": WEIGHTS,
    "Infrastructure-Led": {
        "N_Appreciation": 0.15,
        "N_Affordability": 0.10,
        "N_Infrastructure": 0.40,
        "N_Price_Value": 0.10,
        "N_Demand": 0.10,
        "N_Future_Dev": 0.15,
    },
    "Growth-Led": {
        "N_Appreciation": 0.35,
        "N_Affordability": 0.10,
        "N_Infrastructure": 0.10,
        "N_Price_Value": 0.10,
        "N_Demand": 0.25,
        "N_Future_Dev": 0.10,
    },
    "Affordability-Led": {
        "N_Appreciation": 0.15,
        "N_Affordability": 0.40,
        "N_Infrastructure": 0.10,
        "N_Price_Value": 0.15,
        "N_Demand": 0.10,
        "N_Future_Dev": 0.10,
    },
    "Future-Led": {
        "N_Appreciation": 0.15,
        "N_Affordability": 0.10,
        "N_Infrastructure": 0.15,
        "N_Price_Value": 0.10,
        "N_Demand": 0.10,
        "N_Future_Dev": 0.40,
    },
}


def normalise(series, invert=False):
    """Min-max normalises a pandas Series to a 0–10 scale."""
    lo, hi = series.min(), series.max()
    if hi == lo:
        result = pd.Series(5.0, index=series.index)
    else:
        result = (series - lo) / (hi - lo) * 10
    if invert:
        result = 10 - result
    return result


def _add_normalised_columns(df):
    """Adds N_* normalised score columns to a copy of the dataframe."""
    out = df.copy()
    out["N_Appreciation"] = normalise(out["Price_Appreciation_Pct"])
    out["N_Affordability"] = normalise(out["Price_Per_Sqft"], invert=True)
    out["N_Infrastructure"] = normalise(out["Infrastructure_Score"])
    out["N_Demand"] = normalise(out["Demand_Growth_Score"])
    out["N_Future_Dev"] = normalise(out["Future_Dev_Score"])
    value_ratio = out["Price_Appreciation_Pct"] / out["Price_Per_Sqft"] * 1000
    out["N_Price_Value"] = normalise(value_ratio)
    return out


def _weighted_score(df, weights):
    """Computes a 0–100 weighted score from normalised columns."""
    total = sum(
        df[col] * weights[col]
        for col in weights
    )
    return total * 10


def compute_scores(df):
    """Adds normalised columns and a Computed_Score (0–100) to the dataframe."""
    out = _add_normalised_columns(df)
    out["Computed_Score"] = _weighted_score(out, WEIGHTS).round(1)
    return out


def sensitivity_analysis(df):
    """Returns top-5 locality names per weight scenario as a dict."""
    scored = _add_normalised_columns(df)
    results = {}
    for name, weights in SCENARIOS.items():
        scored["_scenario"] = _weighted_score(scored, weights)
        top5 = (
            scored.sort_values("_scenario", ascending=False)
            .head(5)["Locality"]
            .tolist()
        )
        results[name] = top5
    return results
