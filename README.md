# 🌾 Raithu Mitra AI

### An Explainable Multimodal Framework for Agricultural Decision Intelligence

**Raithu Mitra AI** is an agricultural decision-intelligence platform focused on Andhra Pradesh. It combines AI-powered crop recommendations, crop yield forecasting, weather forecasting, market intelligence, irrigation advisories, and financial scenario simulation into one integrated platform.

> **Project Focus:** AI-powered agricultural decision support for farmers in Andhra Pradesh.

---

## ✨ Key Features

- 🌱 **AI Crop Recommendation:** Recommends suitable crops using soil, weather, and regional information.
- 🌦️ **Weather Forecasting:** Integrates weather information through the Open-Meteo API.
- 🌾 **Crop Yield Forecasting:** Predicts crop yield and estimated production using machine learning.
- 📊 **Market Intelligence:** Analyses historical APMC mandi prices and forecasts market trends.
- 💧 **Smart Irrigation Advisory:** Provides irrigation recommendations based on soil moisture and rainfall.
- 💰 **Financial Scenario Simulator:** Estimates farm profitability under different market and production conditions.
- 🧠 **Explainable AI:** Uses SHAP to explain machine-learning predictions.
- 🇮🇳 **Bilingual Interface:** Supports English and Telugu.
- 📁 **Decision History:** Stores previous recommendations and financial simulations.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, Vite |
| Backend | Spring Boot 3.3.4 |
| Programming Language | Java 21, Python, JavaScript |
| Machine Learning | Scikit-learn |
| AI Explainability | SHAP |
| ML API | FastAPI |
| Database | MySQL 8.4 |
| Authentication | JWT, BCrypt |
| Weather API | Open-Meteo |
| Deployment | Docker, Docker Compose |

---

## 🏗️ System Architecture

```text
             React Frontend (Vite)
                 Port: 5173
                      |
                      |
              Spring Boot API
                 Port: 9292
                      |
             +--------+--------+
             |                 |
             |                 |
          MySQL DB         FastAPI ML
          Port: 3306       Port: 8000
                               |
                       Machine Learning
                               |
                    +----------+----------+
                    |          |          |
                  Crop       Yield      Market
               Prediction  Forecasting Intelligence
```

---

## 🚀 Core Modules

### 1. AI Crop Recommendation
- Supports all 26 districts of Andhra Pradesh.
- Uses soil and environmental parameters.
- Integrates live weather information.
- Uses a soft-voting ensemble model.
- Provides explainable recommendations using SHAP.

### 2. Weather Forecasting
- Weather integration using Open-Meteo.
- Temperature and rainfall information.
- Weather-aware agricultural decision support.

### 3. Crop Yield Forecasting
- Machine-learning-based yield prediction.
- Uses vegetation indices such as NDVI and NDWI.
- Supports Sentinel-1 SAR information (VV/VH).
- Considers soil nutrients and micro-climate information.
- Provides estimated yield and production.

### 4. Agricultural Market Intelligence
- Historical APMC mandi price analysis.
- Market trend visualisation.
- 7-day trend analysis.
- 14-day market price forecasting.

### 5. Smart Irrigation Advisory
- Soil moisture stress analysis.
- Rainfall-based irrigation recommendations.
- 24-hour rainfall and 48-hour precipitation forecast considerations.
- Rule-constrained irrigation guidance.

### 6. What-If Scenario Simulator
- Harvest delay simulation.
- Crop yield variation analysis.
- Market price fluctuation analysis.
- Gross revenue and production cost calculation.
- Estimated net farm returns.

### 7. Explainable AI
- SHAP-based feature importance.
- Transparent model predictions.
- Helps users understand the factors influencing recommendations.

---

## 📊 Machine Learning Information

The project documentation reports the following evaluation figures:

| Model | Reported Performance |
|---|---|
| Crop Classification | 98.86% Accuracy |
| Yield Forecasting | R² = 0.9981 |
| Yield Forecasting | MAE = 0.69 t/ha |

### Dataset Information

- 7,488 historical crop-yield records (2018–2025).
- 34,733 historical APMC mandi observations.
- District-level agricultural information for Andhra Pradesh.

*Note: These are project-reported figures and should be validated against the actual datasets and evaluation results before publication as verified performance metrics.*

---

## ⚙️ Installation and Setup

### Prerequisites

Install the following:

- Node.js
- npm
- Java 21
- Maven
- Python 3
- MySQL 8.4
-
