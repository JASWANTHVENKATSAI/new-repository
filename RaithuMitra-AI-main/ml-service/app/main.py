from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .climate import HistoricalClimate
from .decision import (
    data_sources,
    irrigation_advisory,
    market_forecast,
    market_prices,
    market_trends,
    model_status,
    predict_yield,
    simulate,
    yield_status,
)
from .engine import build_recommendation
from .market import market_context
from .model_store import CropModelStore
from .schemas import (
    CropPredictionInput,
    IrrigationInput,
    MarketQuery,
    MarketRequest,
    RecommendationInput,
    ScenarioInput,
    YieldInput,
)

model_store = CropModelStore()
climate = HistoricalClimate()


@asynccontextmanager
async def lifespan(_: FastAPI):
    model_store.load_or_train()
    yield


app = FastAPI(
    title="Raithu Mitra AI Decision Intelligence ML Service",
    version="2.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "modelLoaded": model_store.model is not None,
        "modelVersion": model_store.metadata.get("modelVersion"),
        "yieldModel": yield_status().get("status"),
    }


@app.get("/ready")
def ready():
    if model_store.model is None:
        raise HTTPException(status_code=503, detail="Model is still loading")
    return {"status": "ready", "modelVersion": model_store.metadata.get("modelVersion")}


@app.get("/model/info")
def model_info():
    return model_store.metadata


@app.post("/predict/crop")
def crop_prediction(payload: CropPredictionInput):
    values = [
        payload.nitrogen,
        payload.phosphorus,
        payload.potassium,
        payload.temperature,
        payload.humidity,
        payload.soil_ph,
        payload.rainfall,
    ]
    return {
        "predictions": [
            {"crop": crop, "modelProbability": round(probability, 4)}
            for crop, probability in model_store.probabilities(values)[:5]
        ],
        "model": model_store.metadata,
    }


@app.post("/predict/recommendation")
def recommendation(payload: RecommendationInput):
    try:
        return build_recommendation(model_store, climate, payload)
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Recommendation processing failed") from exc


@app.post("/predict/market")
def market_prediction(payload: MarketRequest):
    return market_context(payload.commodity, payload.district)


@app.post("/market/prices")
def market_price_series(payload: MarketQuery):
    return market_prices(payload.commodity, payload.district, payload.limit)


@app.post("/market/trends")
def market_trend_series(payload: MarketRequest):
    return market_trends(payload.commodity, payload.district)


@app.post("/market/forecast")
def market_price_forecast(payload: MarketRequest):
    return market_forecast(payload.commodity, payload.district)


@app.post("/irrigation/advisory")
def irrigation(payload: IrrigationInput):
    return irrigation_advisory(payload)


@app.post("/scenarios/simulate")
def scenario(payload: ScenarioInput):
    return simulate(payload)


@app.post("/yield/predict")
def yield_prediction(payload: YieldInput):
    return predict_yield(payload)


@app.get("/yield/status")
def yield_model_status():
    return yield_status()


@app.get("/models/status")
def models_status():
    return model_status(model_store)


@app.get("/models/metrics")
def models_metrics():
    return {
        "cropClassification": model_store.metadata.get("metrics", {}),
        "yieldForecast": yield_status(),
        "marketForecast": {"metric": "MAE", "validation": "Chronological holdout per request"},
    }


@app.get("/data/sources")
def sources():
    return {"sources": data_sources()}


@app.post("/explain/shap")
def explanation(payload: RecommendationInput):
    response = build_recommendation(model_store, climate, payload)
    return {"recommendedCrop": response["recommendedCrop"], "explanation": response["explanation"]}
