"""Transparent crop constraints. They complement, never replace, the classifier."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CropProfile:
    ph: tuple[float, float]
    temperature: tuple[float, float]
    rainfall: tuple[float, float]
    seasons: tuple[str, ...]
    water_requirement: str


PROFILES: dict[str, CropProfile] = {
    "rice": CropProfile((5.0, 7.5), (20, 35), (100, 350), ("Kharif", "Rabi"), "High"), "maize": CropProfile((5.5, 7.5), (18, 33), (50, 200), ("Kharif", "Rabi"), "Medium"),
    "chickpea": CropProfile((6.0, 8.0), (15, 30), (20, 100), ("Rabi",), "Low"), "kidneybeans": CropProfile((5.5, 7.5), (15, 28), (50, 180), ("Rabi", "Kharif"), "Medium"),
    "pigeonpeas": CropProfile((5.0, 7.5), (20, 35), (60, 220), ("Kharif",), "Low"), "mothbeans": CropProfile((6.0, 8.0), (24, 36), (20, 130), ("Kharif", "Summer"), "Low"),
    "mungbean": CropProfile((6.0, 7.5), (24, 35), (40, 160), ("Kharif", "Summer"), "Low"), "blackgram": CropProfile((6.0, 7.5), (24, 34), (50, 180), ("Kharif", "Rabi"), "Low"),
    "lentil": CropProfile((6.0, 8.0), (15, 28), (20, 100), ("Rabi",), "Low"), "pomegranate": CropProfile((5.5, 7.5), (20, 38), (20, 140), ("Kharif", "Rabi", "Summer"), "Low"),
    "banana": CropProfile((5.5, 7.5), (20, 38), (80, 300), ("Kharif", "Rabi", "Summer"), "High"), "mango": CropProfile((5.5, 7.5), (20, 38), (40, 200), ("Kharif", "Rabi", "Summer"), "Medium"),
    "grapes": CropProfile((5.5, 7.5), (15, 35), (20, 120), ("Rabi", "Summer"), "Medium"), "watermelon": CropProfile((6.0, 7.5), (22, 35), (20, 100), ("Rabi", "Summer"), "Medium"),
    "muskmelon": CropProfile((6.0, 7.5), (22, 35), (20, 100), ("Rabi", "Summer"), "Medium"), "apple": CropProfile((5.5, 7.0), (5, 25), (50, 180), ("Rabi",), "Medium"),
    "orange": CropProfile((5.5, 7.5), (15, 35), (50, 200), ("Kharif", "Rabi"), "Medium"), "papaya": CropProfile((5.5, 7.5), (22, 35), (60, 250), ("Kharif", "Rabi", "Summer"), "Medium"),
    "coconut": CropProfile((5.0, 8.0), (22, 35), (100, 350), ("Kharif", "Rabi", "Summer"), "High"), "cotton": CropProfile((5.5, 8.0), (20, 35), (40, 200), ("Kharif",), "Medium"),
    "jute": CropProfile((6.0, 7.5), (22, 35), (100, 300), ("Kharif",), "High"), "coffee": CropProfile((5.0, 6.5), (15, 30), (100, 300), ("Kharif", "Rabi"), "High"),}


def compatibility(crop: str, soil_ph: float, temperature: float, rainfall: float, season: str, regional_soil_ph: float | None = None) -> dict:
    profile = PROFILES.get(crop)
    if not profile:
        return {"score": 0.5, "reasons": ["No rule profile is available for this crop."], "warnings": []}
    # A farmer's measurement remains the main signal.  The survey median only
    # contributes a modest local calibration when the selected district has a
    # reliable soil reference.
    effective_ph = soil_ph if regional_soil_ph is None else round(soil_ph * 0.8 + regional_soil_ph * 0.2, 2)
    checks = {"Soil pH": profile.ph[0] <= effective_ph <= profile.ph[1], "Temperature": profile.temperature[0] <= temperature <= profile.temperature[1], "Rainfall": profile.rainfall[0] <= rainfall <= profile.rainfall[1], "Season": season in profile.seasons}
    score = sum(checks.values()) / len(checks)
    return {"score": round(score, 2), "reasons": [f"{label} is within the documented crop range." for label, passed in checks.items() if passed], "warnings": [f"{label} is outside the rule profile range." for label, passed in checks.items() if not passed], "waterRequirement": profile.water_requirement, "seasonSuitable": checks["Season"], "effectiveSoilPh": effective_ph}
