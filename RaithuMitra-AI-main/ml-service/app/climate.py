from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


class HistoricalClimate:
    def __init__(self) -> None:
        self.path = Path(os.getenv("CLIMATE_DATA_PATH", "../data/processed/climate/Dataset_B_Historical_Climate_2015_2025_Point_15_9_80_5.csv"))
        self.frame: pd.DataFrame | None = None

    def summary(self) -> dict:
        if self.frame is None and self.path.exists():
            frame = pd.read_csv(self.path, parse_dates=["date"])
            frame["month"] = frame.date.dt.month
            self.frame = frame
        if self.frame is None:
            return {"status": "unavailable", "source": "Historical climate dataset unavailable"}
        current_month = datetime.now(timezone.utc).month
        subset = self.frame[self.frame.month == current_month]
        return {"status": "available", "source": "AP historical climate dataset (2015–2025)", "coverage": "Point 15.9, 80.5", "monthlyReference": {"rainfallMm": round(float(subset.rainfall_mm.mean()), 1), "meanTemperatureC": round(float(subset.mean_temp_c.mean()), 1), "humidityPct": round(float(subset.humidity_pct.mean()), 1)}, "dataFreshness": "Historical reference; not a weather forecast"}
