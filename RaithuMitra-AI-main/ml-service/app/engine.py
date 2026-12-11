from __future__ import annotations

from .agronomy import compatibility
from .explainability import local_explanation
from .market import market_context
from .regional_context import local_soil_context


def build_recommendation(model_store, climate, payload) -> dict:
    values = [payload.nitrogen, payload.phosphorus, payload.potassium, payload.temperature, payload.humidity, payload.soil_ph, payload.rainfall]
    model_ranked = model_store.probabilities(values)
    local_soil = local_soil_context(payload.district, payload.latitude, payload.longitude)
    regional_ph = local_soil.get("soilPh") if local_soil.get("status") == "available" else None
    candidates = []
    for crop, probability in model_ranked:
        agronomy = compatibility(crop, payload.soil_ph, payload.temperature, payload.rainfall, payload.season, regional_ph)
        market = market_context(crop, payload.district)
        market_indicator = f"₹{market['modalPrice']:,.0f} · {market['trend']}" if market["status"] == "available" else "No matching mandi record"
        # The trained model supplies the likelihood.  Agronomy is deliberately
        # a gate: a crop outside the selected growing season cannot win simply
        # because the training data assigns it a high probability.
        decision_score = (probability * 0.70) + (agronomy["score"] * 0.30)
        if not agronomy["seasonSuitable"]:
            decision_score *= 0.15
        candidates.append({"cropKey": crop, "crop": crop.replace("_", " ").title(), "modelProbability": round(probability, 4), "agronomicCompatibility": agronomy["score"], "decisionScore": round(decision_score, 4), "seasonSuitable": agronomy["seasonSuitable"], "climateEvidence": "Historical reference available" if climate.summary().get("status") == "available" else "Climate reference unavailable", "marketIndicator": market_indicator, "overallEvidence": "Strong" if probability >= 0.7 and agronomy["score"] >= 0.75 and agronomy["seasonSuitable"] else "Moderate" if decision_score >= 0.35 else "Limited", "reasons": agronomy["reasons"], "warnings": agronomy["warnings"], "waterRequirement": agronomy.get("waterRequirement", "Unknown")})
    candidates.sort(key=lambda candidate: candidate["decisionScore"], reverse=True)
    candidates = candidates[:5]
    top = candidates[0]
    raw_crop = top.pop("cropKey")
    for candidate in candidates:
        candidate.pop("cropKey", None)
    warnings = ["Model probability measures learned class likelihood, not a guaranteed suitability or yield.", "Forecast data is not supplied by this request."]
    if payload.forecast_rainfall is not None:
        warnings.remove("Forecast data is not supplied by this request.")
        warnings.append("Forecast rainfall is a short-horizon signal and does not cover a whole growing season.")
    return {"recommendedCrop": top["crop"], "decisionScore": top["decisionScore"], "candidates": candidates, "model": model_store.metadata, "climate": climate.summary(), "localSoil": local_soil, "market": market_context(raw_crop, payload.district), "explanation": local_explanation(model_store, values, raw_crop), "warnings": warnings, "inputSummary": {"district": payload.district, "season": payload.season, "farmName": payload.farm_name}}
