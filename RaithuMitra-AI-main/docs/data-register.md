# Data register

| Dataset | Location | Coverage | Used by | Notes |
| --- | --- | --- | --- | --- |
| Crop recommendation | `data/raw/Crop_recommendation.csv` | 2,200 labelled observations; N, P, K, temperature, humidity, pH, rainfall and crop | Crop ensemble | Used only for model training. Validate geographic suitability before field deployment. |
| AP soil properties | `data/raw/soil/Dataset_A_AP_Soil_Properties.csv` | Andhra Pradesh locations | Future soil-prefill workflow | Contains missing nutrients in some rows; no automatic imputation is used in the app. |
| AP historical climate | `data/processed/climate/Dataset_B_Historical_Climate_2015_2025_Point_15_9_80_5.csv` | 2015–2025 at point 15.9, 80.5 | Historical monthly reference | Deliberately labelled as historical, not a weather forecast. |
| AP mandi observations | `data/raw/Andhra_Pradesh_Last_2_Year.csv` | 34,733 dated observations; 2024-02 to 2026-02 | Price history, trends, seasonal-naive forecast | Modal price is a market proxy, not a guaranteed farm-gate realization. |
| Yield staging template | `data/datasets/yield_training_template.csv` | Empty schema by design | Future yield-regression ingestion | Contains no synthetic labels and is not used for inference. |

External forecast data is requested server-side from Open-Meteo, without exposing a secret to the browser. The market module uses the bundled AP observations and displays its source, unit, date range, chronological validation, and limitations.
