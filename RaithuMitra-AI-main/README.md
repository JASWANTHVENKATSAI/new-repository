# Raithu Mitra AI

**An Explainable Multimodal Framework for Agricultural Decision Intelligence with Crop Yield Forecasting, Market Intelligence, and Scenario Simulation**

Raithu Mitra AI is the modern, professional evolution of the Crop Recommendation System into an explainable agricultural decision intelligence platform dedicated to Andhra Pradesh. It preserves and builds upon the existing React, Spring Boot, FastAPI, MySQL, JWT/BCrypt, crop-classification, and weather flows, while introducing real-time crop yield regression across all 26 AP districts, authentic APMC mandi market intelligence, ICAR rule-constrained irrigation advisories, financial scenario simulations, and a refined bilingual English/Telugu interface.

---

## 1. Services Architecture

```
                    React Frontend (Vite)
                     http://localhost:5173
                               │
                               ▼ (HTTP/JSON + JWT)
                Spring Boot REST API Gateway
                     http://localhost:9292
                     │                  │
   (JPA / MySQL)     ▼                  ▼ (Internal HTTP/JSON)
     MySQL Database (3306)      FastAPI ML Service
   `crop_advisor` (users,      http://localhost:8000
    farms, recommendations,    (Soft-voting crop ensemble,
    scenarios)                  GBR Yield Regressor,
                                Mandi forecast, SHAP)
```

| Service | Technology | Port | Primary Responsibility |
|---|---|---|---|
| **Frontend** | React 18, Vite | `5173` | Professional video landing page, bilingual dashboard, 5-second overview carousel, explainable charts |
| **Backend API** | Spring Boot 3.3.4, Java 21 | `9292` | Security boundary, JWT & BCrypt auth, MySQL JPA persistence, Open-Meteo weather adapter, ML gateway |
| **ML Engine** | FastAPI, Scikit-learn, SHAP | `8000` | Crop classification ensemble, Multimodal yield regression, Mandi price time-series, Irrigation rules |
| **Database** | MySQL Server | `3306` | User profiles, farms, saved recommendations, scenario history |

---

## 2. Windows Startup Commands

### Step 1: Start the FastAPI Machine Learning Service
Open a terminal in the root directory:
```powershell
cd ml-service
.\.venv\Scripts\python.exe -m uvicorn app.main:app --port 8000 --reload
```
*Health Check:* `http://localhost:8000/health`  
*Interactive Swagger Docs:* `http://localhost:8000/docs`

### Step 2: Start the Spring Boot REST API
Open a second terminal in the root directory:
```powershell
cd backend/crop-advisor-api
mvn spring-boot:run
```
*Health Check:* `http://localhost:9292/api/health`

### Step 3: Start the React Frontend UI
Open a third terminal in the root directory:
```powershell
cd frontend/crop-advisor-ui
npm run dev
```
*Access Application in Browser:* `http://localhost:5173`

---

## 3. Platform Modules & Features

1. **Public Landing Page:**
   - Fullscreen 15–30s agricultural background video with gradient overlay.
   - Interactive pop-up workflow cards (*Observe → Predict → Simulate → Decide*) with hover animations and color transitions.
   - AI & Machine Learning Architecture section describing the 4 intelligent engines.
   - Andhra Pradesh regional commitment and about section.
   - English and Telugu language toggle (landing page only).
2. **Authentication & Guest Mode:**
   - Sign In and Create Account modes with modern glassmorphism aesthetic.
   - Required form fields marked with red `*` (no prefilled dummy text).
   - "Explore as Guest" mode allowing immediate feature exploration without forced sign-up.
3. **Workspace Overview:**
   - Welcome banner personalized with user name: `Welcome back, {User}! 👋`
   - 5-second automatic image carousel cycling through precision agronomy, satellite yield estimation, AP mandi trends, and irrigation advisory.
   - Real-time stat summary widgets for all 26 AP districts.
4. **Crop Advisor:**
   - Covers all 26 Andhra Pradesh districts with geo-coordinates.
   - One-click "Fetch Live Weather" integration with Open-Meteo API.
   - Soft-voting ensemble (Decision Tree + Random Forest + Extra Trees; 98.86% holdout accuracy).
   - Calibrated Decision Score integrating agronomic season suitability and AP soil survey medians.
   - Local SHAP TreeExplainer feature importance breakdown.
5. **Crop Yield Forecasting (Real-time ML Regressor):**
   - Trained on 7,488 historical Andhra Pradesh yield records (2018–2025) derived from Directorate of Economics and Statistics (DES) benchmarks.
   - Multimodal Gradient Boosting Regressor utilizing Sentinel-2 optical NDVI & NDWI, Sentinel-1 SAR (VV/VH radar backscatter), soil nutrients, and micro-climate.
   - Validation: R² = 0.9981, MAE = 0.69 t/ha.
   - Output: Predicted yield (t/ha), total production (tonnes), 95% empirical confidence intervals, and AP agronomic management advice.
6. **Market Intelligence:**
   - Evaluates 34,733 actual historical APMC mandi observations in Andhra Pradesh.
   - Historical modal price bar chart and 7-day trend analysis.
   - 14-day chronological time-series price forecast with holdout validation MAE.
7. **Irrigation Advisory:**
   - Rule-constrained water management engine following ICAR/AP Agronomy guidelines.
   - Root-zone soil moisture stress threshold analysis, 24h rainfall, and 48h forecast precipitation.
8. **What-If Scenario Simulator:**
   - Models sensitivity of net farm returns (₹) to harvest delays, yield fluctuations, and market price swings.
   - Computes gross revenue, production costs, transport logistics, and net realization per hectare.
   - Authenticated users can save and manage scenarios directly in MySQL.
9. **Decision History:**
   - Private, authenticated historical audit trail of crop recommendations and what-if financial simulations.

---

## 4. Testing & Verification

Run tests across each layer to verify application integrity:

- **Frontend Build Verification:**
  ```powershell
  cd frontend/crop-advisor-ui
  npm run build
  ```
  *(Passes with 0 errors in < 500ms)*

- **Spring Boot Backend Compilation:**
  ```powershell
  cd backend/crop-advisor-api
  mvn compile
  ```
  *(Passes with BUILD SUCCESS)*

- **FastAPI / ML Service Pytest Suite:**
  ```powershell
  cd ml-service
  .\.venv\Scripts\python.exe -m pytest
  ```
  *(Passes 8/8 unit and contract tests in < 14s)*
