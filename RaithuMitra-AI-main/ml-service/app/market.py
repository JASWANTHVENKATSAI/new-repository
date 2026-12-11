"""Mandi price context from the bundled Andhra Pradesh market CSV.

This is intentionally a historical indicator, not a price forecast. The source file
contains the price observations supplied with the project and is read once per process.
"""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from datetime import datetime
from functools import lru_cache
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "raw" / "Andhra_Pradesh_Last_2_Year.csv"

# Model labels and mandi commodity labels are not identical. These conservative
# aliases only broaden matching; they never invent a price when no row exists.
COMMODITY_ALIASES = {
    "rice": ("paddy", "rice"), "maize": ("maize", "corn"),
    "chickpea": ("bengal gram", "gram", "chickpea"),
    "kidneybeans": ("rajma", "kidney"), "pigeonpeas": ("red gram", "tur", "arhar", "pigeon"),
    "mothbeans": ("moth",), "mungbean": ("green gram", "moong", "mung"),
    "blackgram": ("black gram", "urad"), "lentil": ("masoor", "lentil"),
    "pomegranate": ("pomegranate",), "banana": ("banana",), "mango": ("mango",),
    "grapes": ("grapes", "grape"), "watermelon": ("water melon", "watermelon"),
    "muskmelon": ("musk melon", "muskmelon"), "apple": ("apple",),
    "orange": ("orange",), "papaya": ("papaya",), "coconut": ("coconut",),
    "cotton": ("cotton",), "jute": ("jute",), "coffee": ("coffee",),
}
DISTRICT_ALIASES = {"chittoor": "chittor", "ysr kadapa": "kadapa", "spsr nellore": "nellore"}


def _normalise(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(value).lower()).strip()


def _number(value: str) -> float | None:
    try:
        return float(str(value).replace(",", ""))
    except (TypeError, ValueError):
        return None


@lru_cache(maxsize=1)
def _rows() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    parsed = []
    with DATA_FILE.open("r", encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            try:
                observed_on = datetime.strptime(row.get("Arrival_Date", ""), "%d/%m/%Y").date()
            except ValueError:
                continue
            modal = _number(row.get("Modal_Price", ""))
            if modal is None:
                continue
            parsed.append({
                "district": _normalise(row.get("District", "")),
                "market": row.get("Market", "Unknown market").strip(),
                "commodity": row.get("Commodity", "Unknown commodity").strip(),
                "commodity_key": _normalise(row.get("Commodity", "")),
                "date": observed_on, "min": _number(row.get("Min_Price", "")),
                "max": _number(row.get("Max_Price", "")), "modal": modal,
            })
    return parsed


def _matches_commodity(commodity: str, row_commodity: str) -> bool:
    key = _normalise(commodity).replace(" ", "")
    terms = COMMODITY_ALIASES.get(key, (key,))
    return any(term in row_commodity for term in terms)


def market_context(commodity: str, district: str) -> dict:
    """Return latest matching mandi observations and a simple observed-price trend."""
    requested_district = DISTRICT_ALIASES.get(_normalise(district), _normalise(district))
    matching = [row for row in _rows() if row["district"] == requested_district and _matches_commodity(commodity, row["commodity_key"])]
    if not matching:
        return {"status": "no_records", "commodity": commodity, "district": district,
                "message": "No matching mandi observation was found in the bundled Andhra Pradesh dataset.", "source": DATA_FILE.name}

    grouped = defaultdict(list)
    for row in matching:
        grouped[row["date"]].append(row["modal"])
    dates = sorted(grouped, reverse=True)
    latest = [row for row in matching if row["date"] == dates[0]]
    latest_average = sum(grouped[dates[0]]) / len(grouped[dates[0]])
    previous_average = sum(grouped[dates[1]]) / len(grouped[dates[1]]) if len(dates) > 1 else None
    trend = "insufficient history" if previous_average is None else "up" if latest_average > previous_average else "down" if latest_average < previous_average else "steady"
    return {
        "status": "available", "commodity": commodity, "district": district,
        "market": ", ".join(sorted({row["market"] for row in latest})[:3]),
        "observationDate": dates[0].isoformat(), "modalPrice": round(latest_average, 2),
        "minPrice": round(min(row["min"] for row in latest if row["min"] is not None), 2) if any(row["min"] is not None for row in latest) else None,
        "maxPrice": round(max(row["max"] for row in latest if row["max"] is not None), 2) if any(row["max"] is not None for row in latest) else None,
        "trend": trend, "observationCount": len(latest), "unit": "₹/quintal (mandi dataset convention)",
        "source": DATA_FILE.name, "message": "Historical mandi context only; it is not a future price forecast.",
    }
