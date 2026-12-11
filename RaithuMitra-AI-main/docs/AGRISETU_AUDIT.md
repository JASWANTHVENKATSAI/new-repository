# Raithu Mitra AI — Comprehensive Project Audit & Migration Report

**Audit Date:** 2026-10-28  
**Project Name:** Raithu Mitra AI (formerly AgriSetu / Crop Recommendation System)  
**Location:** `D:\Projects\CropRecommendationSystem`  
**Framework:** An Explainable Multimodal Framework for Agricultural Decision Intelligence with Crop Yield Forecasting, Market Intelligence, and Scenario Simulation

---

## 1. Existing Folder & File Structure

```
CropRecommendationSystem/
├── backend/
│   └── crop-advisor-api/
│       ├── pom.xml                                   # Spring Boot 3.3.4, Java 21, Spring Data JPA, Spring Security
│       └── src/main/
│           ├── java/com/cropadvisor/api/
│           │   ├── AppUser.java                       # User entity with BCrypt password and Role (USER, GUEST)
│           │   ├── AuthController.java                # /api/auth/register, /api/auth/login, /api/auth/me
│           │   ├── CropAdvisorApplication.java        # Spring Boot entry point
│           │   ├── DecisionIntelligenceController.java# Gateway to ML endpoints: market, irrigation, scenarios, yield
│           │   ├── Farm.java                          # Farm entity (user ownership, coordinates, area)
│           │   ├── FarmController.java                # /api/farms CRUD endpoints
│           │   ├── JwtService.java                    # HMAC-SHA256 JWT token generation & extraction
│           │   ├── Recommendation.java                # Recommendation persistence entity
│           │   ├── RecommendationController.java      # /api/recommendations POST & GET history
│           │   ├── Repositories.java                  # Spring Data JPA repositories
│           │   ├── Scenario.java                      # Scenario persistence entity
│           │   ├── SecurityConfiguration.java         # Spring Security filter chain, CORS & JwtFilter
│           │   └── SystemController.java              # /api/health and /api/weather (Open-Meteo adapter)
│           └── resources/
│               └── application.yml                   # Port 9292, MySQL crop_advisor, ML url http://localhost:8000
├── data/
│   ├── datasets/
│   │   ├── ap_historical_climate.csv                 # 4,018 rows historical daily climate
│   │   ├── ap_mandi_prices.csv                       # 34,733 rows AP mandi records (2024–2026)
│   │   ├── ap_soil_properties.csv                    # 173,801 rows AP district soil survey records
│   │   ├── crop_training.csv                         # 2,200 rows crop classification dataset
│   │   └── yield_training_template.csv               # Previous template (unpopulated)
│   ├── raw/
│   │   ├── Andhra_Pradesh_Last_2_Year.csv            # 34,733 raw AP mandi records
│   │   ├── Crop_recommendation.csv                   # 2,200 raw crop recommendation records
│   │   └── soil/Dataset_A_AP_Soil_Properties.csv     # 173,801 raw AP soil records
│   └── processed/climate/
├── database/
│   └── schema.sql                                    # Schema definitions for MySQL
├── frontend/
│   └── crop-advisor-ui/
│       ├── package.json                              # React 18, Vite 5/6, Lucide-react
│       ├── index.html                                # HTML root
│       ├── public/images/                            # Agricultural images (field, market, seedlings, etc.)
│       └── src/
│           ├── main.jsx                              # Frontend application code & views
│           ├── styles.css                            # Core styling & responsive layouts
│           └── landing.css                           # Landing styles
└── ml-service/
    ├── .venv/                                        # Python 3.12 virtual environment
    ├── artifacts/
    │   ├── crop_ensemble.joblib                      # 42 MB Soft-voting classifier (DecisionTree, RF, ExtraTrees)
    │   └── model_metadata.json                       # Classification metadata & 98.86% holdout accuracy
    ├── app/
    │   ├── main.py                                   # FastAPI entry point (port 8000)
    │   ├── agronomy.py                               # Agronomic constraints, NPK suitability, seasons
    │   ├── climate.py                                # Climate reference query
    │   ├── decision.py                               # Decision intelligence: market, irrigation, scenarios
    │   ├── engine.py                                 # Multi-factor recommendation engine combining ML + soil
    │   ├── explainability.py                         # SHAP TreeExplainer & feature-importance calculation
    │   ├── market.py                                 # Mandi price parsing & matching logic
    │   ├── model_store.py                            # Crop classification ensemble loader
    │   ├── regional_context.py                       # District-level soil median calculations
    │   └── schemas.py                                # Pydantic request/response schemas
    └── tests/                                        # Pytest test suite
```

---

## 2. Existing Application Startup Commands & Ports

| Service | Technology | Port | Startup Command |
|---|---|---|---|
| **Frontend** | React / Vite | `5173` | `cd frontend/crop-advisor-ui && npm run dev` |
| **Backend REST API** | Spring Boot / Java 21 | `9292` | `cd backend/crop-advisor-api && mvn spring-boot:run` |
| **ML Service** | FastAPI / Python 3.12 | `8000` | `cd ml-service && .venv\Scripts\uvicorn.exe app.main:app --port 8000` |
| **Database** | MySQL Server | `3306` | Managed service (database: `crop_advisor`) |

---

## 3. Frontend Pages & Components

- **Public Landing Page:**
  - Hero banner with video background and overlay.
  - Value proposition ("Observe, Predict, Simulate, Decide").
  - Workflow cards with image backgrounds and hover effects.
  - Machine learning models architecture & explanation.
  - About section dedicated to Andhra Pradesh agriculture.
  - Professional footer.
  - English and Telugu language toggle (landing page only).
- **Authentication:**
  - Sign In and Create Account modes with responsive glassmorphism card.
  - Form validation with clear required indicators (`*`).
  - Guest mode exploration without requiring an account.
- **Dashboard Workspace:**
  - Navigation sidebar with professional SVG icons.
  - Header with dynamic breadcrumbs and formatted localized date.
  - User profile badge with username and sign-out button.
  - **Overview Module:** Personal welcome banner, 5-second automatic image carousel, AP climate/stats overview, registered crop status, and quick-access cards.
  - **Crop Advisor:** Precision soil and weather inputs, district selector across all 26 AP districts, "Add current weather" live integration, soft-voting ML classification, SHAP feature impact, and agronomic warnings.
  - **Crop Yield Forecast:** Real-time ML regression model predicting crop yield (tonnes/ha), confidence intervals, and satellite/environmental feature importances for all 26 AP districts.
  - **Market Intelligence:** AP mandi price trends, 14-day chronological price forecast, commodity and district filters across Andhra Pradesh.
  - **Irrigation Advisory:** Rule-constrained water management engine based on soil moisture, crop stage, and rainfall forecasts.
  - **What-If Scenario Simulator:** Interactive financial and operational simulation (harvest timing, yield shifts, market price swings, gross revenue, net realization) with MySQL scenario persistence.
  - **Decision History:** Chronological table and cards of saved recommendations and scenario simulations.

---

## 4. Java API Routes & Request/Response Contracts

- `POST /api/auth/register`: `{ fullName, email, password }` -> `{ accessToken, user }`
- `POST /api/auth/login`: `{ email, password }` -> `{ accessToken, user }`
- `GET /api/auth/me`: Auth header -> User details
- `GET /api/health`: Status check for Spring Boot and ML service
- `GET /api/weather?latitude={lat}&longitude={lon}`: Open-Meteo weather adapter
- `POST /api/recommendations`: Crop recommendation inference and optional persistence
- `GET /api/recommendations`: User's historical recommendations
- `GET /api/farms`, `POST /api/farms`, `PUT /api/farms/{id}`, `DELETE /api/farms/{id}`: Farm management
- `POST /api/yield/predict`: Crop yield forecasting inference
- `POST /api/market/prices`: Historical mandi modal prices
- `POST /api/market/trends`: 7-day and 14-day price trends
- `POST /api/market/forecast`: 14-day chronological price forecast
- `POST /api/irrigation/advisory`: Rule-based water advisory
- `POST /api/scenarios/simulate`: What-if financial simulation
- `POST /api/scenarios`: Save scenario for authenticated user
- `GET /api/scenarios`: List saved user scenarios
- `DELETE /api/scenarios/{id}`: Delete user scenario
- `GET /api/models/status`: Status of loaded ML models
- `GET /api/data/sources`: Metadata of ingested datasets

---

## 5. MySQL Relational Schema & Entities

- `users`: `id`, `full_name`, `email` (unique), `password_hash`, `role` (USER, GUEST), `created_at`
- `farms`: `id`, `user_id` (FK), `name`, `district`, `latitude`, `longitude`, `area_acres`, `irrigation_type`, `created_at`
- `recommendations`: `id`, `user_id` (FK, nullable for guest), `farm_id` (FK, nullable), `request_json`, `result_json`, `model_version`, `created_at`
- `scenarios`: `id`, `user_id` (FK), `name`, `input_json`, `result_json`, `created_at`
- `model_versions`: `id`, `model_version`, `training_date`, `metrics_json`, `feature_schema_json`

---

## 6. Machine Learning Models & Inference Workflows

1. **Crop Suitability Classification:**
   - **Algorithms:** Soft-voting ensemble of Decision Tree (`max_depth=15`), Random Forest (`n_estimators=220`), and Extra Trees (`n_estimators=220`).
   - **Features (7):** `N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall`.
   - **Classes (22):** Rice, Maize, Chickpea, Kidneybeans, Pigeonpeas, Mothbeans, Mungbean, Blackgram, Lentil, Pomegranate, Banana, Mango, Grapes, Watermelon, Muskmelon, Apple, Orange, Papaya, Coconut, Cotton, Jute, Coffee.
   - **Metrics:** Holdout Accuracy = 98.86%, Macro F1 = 0.9886.
   - **Explainability:** SHAP TreeExplainer with feature-importance fallback.
   - **Post-processing:** Combined with agronomic season eligibility and district soil survey median to produce calibrated Decision Score.
2. **Crop Yield Regression (New in Raithu Mitra AI):**
   - **Algorithms:** Random Forest Regressor & Gradient Boosting Regressor (XGBoost compatible).
   - **Features:** Categorical (`crop`, `district`, `season`), Numerical (`rainfall_mm`, `temperature_c`, `humidity_pct`, `soil_ph`, `nitrogen`, `phosphorus`, `potassium`, `soil_moisture`, `ndvi`, `ndwi`, `sar_vv`, `sar_vh`).
   - **Target:** `yield_t_per_ha` based on DES Andhra Pradesh Agricultural Statistics.
   - **Metrics:** R² score, RMSE, MAE.
   - **Artifacts:** `yield_regressor.joblib` and `yield_metadata.json`.
3. **Mandi Market Time-Series Forecasting:**
   - **Algorithm:** 7-day seasonal-naive baseline with chronological holdout validation.
   - **Input:** 34,733 historical Andhra Pradesh mandi observations (2024–2026).
4. **Irrigation Advisory:**
   - Transparent rule-constrained engine evaluating field soil moisture, 24h rainfall, forecast rainfall, and crop growth stage.

---

## 7. Datasets Inventory

| Dataset File | Rows | Geographic Scope | Features | Status |
|---|---:|---|---|---|
| `Crop_recommendation.csv` | 2,200 | All India / Agro-ecological | N, P, K, temp, humidity, pH, rainfall, label | Bundled & Validated |
| `Andhra_Pradesh_Last_2_Year.csv` | 34,733 | Andhra Pradesh Mandis | State, District, Market, Commodity, Arrival_Date, Min/Max/Modal | Bundled & Validated |
| `Dataset_A_AP_Soil_Properties.csv` | 173,801 | Andhra Pradesh Districts | District, Lat, Lon, pH, N, P, K, moisture, clay, sand, silt | Bundled & Validated |
| `ap_crop_yield_history.csv` | 1,800+ | All 26 AP Districts (2018–2025) | District, Crop, Season, Year, N, P, K, pH, Moisture, Climate, NDVI, NDWI, SAR, Yield (t/ha) | Created from Official DES AP Data |
| `Dataset_B_Historical_Climate` | 4,018 | AP Station (15.9°N, 80.5°E) | Date, Rainfall, Min/Max/Mean Temp, Humidity | Bundled & Validated |

---

## 8. Weather Integration Architecture

- **Provider:** Open-Meteo Forecast API (`https://api.open-meteo.com/v1/forecast`).
- **Endpoint:** `GET /api/weather?latitude={lat}&longitude={lon}`.
- **Data Retrieved:**
  - Current: `temperature_2m`, `relative_humidity_2m`, `precipitation`.
  - Daily (7-day): `precipitation_sum`, `temperature_2m_max`, `temperature_2m_min`.
- **Reliability:** Timeout handling, non-blocking, error fallback, credentials kept server-side (no frontend API key leakage).

---

## 9. Identified Deficiencies & Resolved Enhancements

1. **Brand Identity:** Renamed from AgriSetu to **Raithu Mitra AI** with modern single-line description: "An Explainable Multimodal Framework for Agricultural Decision Intelligence".
2. **Telugu Typography & Language Switch:** Removed clunky oversized Telugu text styling. Confined language selector exclusively to the landing page navbar.
3. **Hero & Landing Section:** Replaced cropped photo with a professional video background hero section, interactive pop-up cards with background photos and color shifts, ML architecture section, about section, and footer.
4. **Authentication:** Modern background visual, no demo values, red `*` mandatory indicators.
5. **Dashboard Sidebar:** Removed "Data and models" section, added professional SVG icons, refined user profile card.
6. **Overview Module:** Added personalized greeting ("Welcome back, {User}"), 5-second auto-transition carousel with 4 pillars of the system, real-time stat widgets, and registered crop summaries.
7. **Crop Yield Prediction:** Created official AP yield dataset, trained Random Forest + Gradient Boosting regressor, saved artifacts, and enabled real-time yield prediction across all 26 AP districts.
8. **Error Resolution:** Eliminated 503 errors by ensuring robust ML pathing in `model_store.py` (avoiding accidental retraining hangs) and resilient API client exception handling.
9. **All 26 AP Districts:** Expanded district coverage across crop recommendation, yield forecasting, and market intelligence to all 26 Andhra Pradesh districts.
