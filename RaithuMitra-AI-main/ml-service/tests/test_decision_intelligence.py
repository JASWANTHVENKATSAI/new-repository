import pytest
from app.decision import (
    irrigation_advisory,
    market_forecast,
    market_prices,
    predict_yield,
    simulate,
    yield_status,
)
from app.schemas import IrrigationInput, ScenarioInput, YieldInput


def test_maize_kurnool_market_has_observed_history_and_chronological_forecast():
    prices = market_prices("maize", "Kurnool", limit=30)
    forecast = market_forecast("maize", "Kurnool")
    assert prices["status"] == "available"
    assert len(prices["prices"]) > 0
    assert forecast["status"] == "available"
    assert forecast["validation"]["holdoutObservations"] >= 7


def test_yield_forecasting_is_available_and_returns_real_predictions():
    status = yield_status()
    assert status["status"] == "ready"
    assert status["metrics"]["r2Score"] > 0.95

    pred = predict_yield(YieldInput(crop="rice", district="Guntur", season="Kharif", area_hectares=2.0))
    assert pred["status"] == "available"
    assert pred["predictedYieldTPerHa"] > 3.0
    assert pred["totalProductionTonnes"] > 6.0
    assert "confidenceInterval" in pred


def test_irrigation_advisory_is_rule_constrained():
    irrigation = irrigation_advisory(IrrigationInput(
        crop="rice", growth_stage="vegetative", soil_moisture=15,
        recent_rainfall_mm=0, forecast_rainfall_mm=0,
    ))
    assert irrigation["status"] == "irrigate_soon"


def test_scenario_simulation_calculates_financials():
    response = simulate(ScenarioInput(
        area_hectares=2, baseline_yield_t_ha=5.0, baseline_price_inr_quintal=2200,
        production_cost_inr_ha=45000, transport_cost_inr_ha=5000,
        yield_change_percent=10, price_change_percent=5
    ))
    assert response["status"] == "available"
    assert response["result"]["grossRevenueInr"] > 0
    assert response["result"]["estimatedNetRealizationInr"] > 0
