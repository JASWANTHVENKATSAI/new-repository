"""District-level soil context from the bundled Andhra Pradesh soil survey.

The crop classifier was trained on crop-environment rows that do not contain a
district column.  This module deliberately keeps regional context separate from
the classifier so the application never claims that district was a learned ML
feature.  It supplies a small, inspectable local-soil adjustment to the final
recommendation instead.
"""
from __future__ import annotations

import os
import re
from functools import lru_cache
from pathlib import Path

import pandas as pd


DATA_FILE = Path(os.getenv("SOIL_DATA_PATH", Path(__file__).resolve().parents[2] / "data" / "raw" / "soil" / "Dataset_A_AP_Soil_Properties.csv"))


def _normalise(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value).lower())


@lru_cache(maxsize=1)
def _soil_rows() -> pd.DataFrame:
    if not DATA_FILE.exists():
        return pd.DataFrame()
    rows = pd.read_csv(DATA_FILE)
    required = {"district", "latitude", "longitude", "pH", "soil_moisture_percent"}
    if not required.issubset(rows.columns):
        return pd.DataFrame()
    return rows.dropna(subset=["latitude", "longitude", "pH"]).copy()


def local_soil_context(district: str, latitude: float | None, longitude: float | None) -> dict:
    """Return a selected district profile, falling back to the nearest survey area."""
    rows = _soil_rows()
    if rows.empty:
        return {"status": "unavailable", "message": "Andhra Pradesh soil survey data is unavailable."}

    key = _normalise(district)
    matching = rows[rows["district"].map(_normalise) == key]
    source = "district survey median"
    if matching.empty and latitude is not None and longitude is not None:
        # Squared distance is sufficient for the small AP survey coverage and
        # avoids presenting a false precision calculation.
        distance = (rows["latitude"] - latitude) ** 2 + (rows["longitude"] - longitude) ** 2
        nearest_index = distance.idxmin()
        nearest_district = rows.loc[nearest_index, "district"]
        matching = rows[rows["district"] == nearest_district]
        source = "nearest Andhra Pradesh survey area"
    if matching.empty:
        matching = rows
        source = "Andhra Pradesh survey median"

    return {
        "status": "available",
        "source": source,
        "referenceDistrict": str(matching["district"].iloc[0]),
        "soilPh": round(float(matching["pH"].median()), 2),
        "soilMoisture": round(float(matching["soil_moisture_percent"].median()), 2),
        "sampleCount": int(len(matching)),
    }
