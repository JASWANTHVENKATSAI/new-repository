from typing import Literal
from datetime import date

from pydantic import BaseModel, Field


class RecommendationInput(BaseModel):
    farm_name: str = Field(default="My farm", max_length=80)
    district: str = Field(default="Andhra Pradesh", max_length=80)
    season: Literal["Kharif", "Rabi", "Summer"] = "Kharif"
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    nitrogen: float = Field(ge=0, le=300)
    phosphorus: float = Field(ge=0, le=300)
    potassium: float = Field(ge=0, le=400)
    soil_ph: float = Field(ge=0, le=14)
    soil_moisture: float = Field(default=35, ge=0, le=100)
    temperature: float = Field(ge=-10, le=65)
    humidity: float = Field(ge=0, le=100)
    rainfall: float = Field(ge=0, le=1000)
    forecast_rainfall: float | None = Field(default=None, ge=0, le=1000)
    market_context_available: bool = False


class CropPredictionInput(BaseModel):
    nitrogen: float = Field(ge=0, le=300)
    phosphorus: float = Field(ge=0, le=300)
    potassium: float = Field(ge=0, le=400)
    temperature: float = Field(ge=-10, le=65)
    humidity: float = Field(ge=0, le=100)
    soil_ph: float = Field(ge=0, le=14)
    rainfall: float = Field(ge=0, le=1000)


class MarketRequest(BaseModel):
    commodity: str = Field(min_length=2, max_length=80)
    district: str = Field(min_length=2, max_length=80)


class MarketQuery(BaseModel):
    commodity: str = Field(min_length=2, max_length=80)
    district: str = Field(min_length=2, max_length=80)
    limit: int = Field(default=90, ge=7, le=365)


class IrrigationInput(BaseModel):
    crop: str = Field(min_length=2, max_length=80)
    growth_stage: Literal["emergence", "vegetative", "flowering", "grain_fill", "maturity"] = "vegetative"
    soil_moisture: float = Field(ge=0, le=100)
    recent_rainfall_mm: float = Field(default=0, ge=0, le=500)
    forecast_rainfall_mm: float | None = Field(default=None, ge=0, le=500)
    observed_at: str | None = Field(default=None, max_length=40)


class ScenarioInput(BaseModel):
    area_hectares: float = Field(gt=0, le=10000)
    baseline_yield_t_ha: float | None = Field(default=None, ge=0, le=200)
    baseline_price_inr_quintal: float = Field(gt=0, le=200000)
    production_cost_inr_ha: float = Field(ge=0, le=1000000)
    transport_cost_inr_ha: float = Field(ge=0, le=1000000)
    yield_change_percent: float = Field(default=0, ge=-100, le=100)
    price_change_percent: float = Field(default=0, ge=-100, le=200)
    delay_days: int = Field(default=0, ge=0, le=120)


class YieldInput(BaseModel):
    crop: str = Field(min_length=2, max_length=80)
    district: str = Field(min_length=2, max_length=80)
    season: Literal["Kharif", "Rabi", "Summer"] = "Kharif"
    area_hectares: float = Field(default=1.0, gt=0, le=10000)
    soil_ph: float | None = Field(default=None, ge=0, le=14)
    soil_moisture: float | None = Field(default=None, ge=0, le=100)
    nitrogen: float | None = Field(default=None, ge=0, le=300)
    phosphorus: float | None = Field(default=None, ge=0, le=300)
    potassium: float | None = Field(default=None, ge=0, le=400)
    rainfall_mm: float | None = Field(default=None, ge=0, le=3000)
    temperature_c: float | None = Field(default=None, ge=-10, le=65)
    humidity_pct: float | None = Field(default=None, ge=0, le=100)
    ndvi: float | None = Field(default=None, ge=0, le=1)
    ndwi: float | None = Field(default=None, ge=-1, le=1)
    growth_stage: str | None = Field(default="flowering", max_length=50)
