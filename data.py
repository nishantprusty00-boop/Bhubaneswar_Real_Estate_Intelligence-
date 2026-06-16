"""Locality data for the REO dashboard."""

import pandas as pd
import streamlit as st

_COLUMNS = [
    "Locality", "Rank", "Score", "Tier", "Price_Per_Sqft",
    "Price_Appreciation_Pct", "Infrastructure_Score", "Demand_Growth_Score",
    "Future_Dev_Score", "Active_Listings", "Lat", "Lng",
]

_ROWS = [
    ["Tamando", 1, 78.3, "HIGH", 4500, 9.2, 7, 8, 8, 312, 20.2042, 85.7394],
    ["Jatni", 2, 77.6, "HIGH", 3900, 8.8, 6, 8, 9, 142, 20.1641, 85.7056],
    ["Damana", 3, 76.3, "HIGH", 4600, 8.6, 7, 8, 9, 175, 20.3312, 85.8467],
    ["Gothapatna", 4, 71.6, "HIGH", 4700, 8.4, 7, 8, 8, 228, 20.2723, 85.7862],
    ["Sundarpada", 5, 65.5, "HIGH", 4800, 8.1, 7, 7, 8, 245, 20.2186, 85.7805],
    ["Trisulia", 6, 63.3, "MEDIUM", 5100, 7.8, 7, 7, 9, 198, 20.3847, 85.8562],
    ["Pandra", 7, 60.8, "MEDIUM", 5300, 7.0, 8, 7, 8, 203, 20.3103, 85.8442],
    ["Pokhariput", 8, 60.6, "MEDIUM", 5000, 7.6, 7, 7, 8, 185, 20.2455, 85.8113],
    ["Kalinga Nagar", 9, 60.4, "MEDIUM", 5400, 7.1, 8, 7, 8, 193, 20.2516, 85.8224],
    ["Khandagiri", 10, 51.3, "MEDIUM", 5800, 7.2, 8, 6, 7, 276, 20.2592, 85.7717],
    ["Bhimtangi", 11, 50.8, "MEDIUM", 5200, 7.4, 6, 7, 8, 221, 20.2789, 85.8156],
    ["Balianta", 12, 49.3, "MEDIUM", 4200, 6.5, 6, 6, 7, 167, 20.1721, 85.7523],
    ["Patia", 13, 48.4, "MEDIUM", 6200, 6.1, 9, 7, 6, 489, 20.3518, 85.8190],
    ["Niladri Vihar", 14, 41.3, "WATCH", 5900, 6.8, 7, 6, 7, 308, 20.3241, 85.8198],
    ["Mancheswar", 15, 41.2, "WATCH", 5600, 6.3, 7, 6, 7, 267, 20.2962, 85.8631],
    ["Shastri Nagar", 16, 38.7, "WATCH", 6100, 6.0, 8, 6, 6, 289, 20.2648, 85.8431],
    ["Infocity / CSpur", 17, 35.6, "WATCH", 6800, 5.5, 9, 6, 6, 398, 20.3480, 85.8024],
    ["Baramunda", 18, 33.6, "WATCH", 6500, 5.8, 8, 6, 6, 341, 20.2831, 85.7938],
    ["Saheed Nagar", 19, 20.4, "WATCH", 6900, 5.2, 8, 5, 5, 412, 20.2968, 85.8345],
    ["Nayapalli", 20, 20.0, "WATCH", 7500, 5.0, 9, 5, 5, 521, 20.2863, 85.8087],
]


@st.cache_data
def get_data():
    """Returns a DataFrame of all 20 Bhubaneswar locality records."""
    return pd.DataFrame(_ROWS, columns=_COLUMNS)


TIER_COLORS = {"HIGH": "#0D7C6E", "MEDIUM": "#C47D0E", "WATCH": "#B03A2E"}
