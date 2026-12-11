from app.main import recommendation, crop_prediction, model_store
from app.schemas import RecommendationInput, CropPredictionInput


def test_recommendation_returns_separate_evidence_components():
    model_store.load_or_train()
    payload = RecommendationInput(
        farm_name="Test Field", district="Andhra Pradesh", season="Kharif",
        nitrogen=90, phosphorus=42, potassium=43, soil_ph=6.5,
        soil_moisture=36, temperature=25, humidity=82, rainfall=203,
    )
    body = recommendation(payload)
    assert body["recommendedCrop"] == "Rice"
    assert body["candidates"][0]["modelProbability"] != body["candidates"][0]["agronomicCompatibility"]
    assert body["explanation"][0]["method"] == "Tree SHAP"
    assert "decisionScore" in body
    assert body["localSoil"]["status"] in {"available", "unavailable"}


def test_season_ineligible_crop_is_not_selected_over_eligible_candidates():
    model_store.load_or_train()
    payload = RecommendationInput(
        farm_name="Season Test", district="Anakapalli", season="Summer",
        latitude=17.69, longitude=83.003, nitrogen=90, phosphorus=42,
        potassium=43, soil_ph=6.5, soil_moisture=36, temperature=30,
        humidity=66, rainfall=529,
    )
    body = recommendation(payload)
    assert body["candidates"][0]["seasonSuitable"] is True


def test_district_soil_context_changes_the_decision_score():
    common = {"farm_name": "District Test", "season": "Kharif", "nitrogen": 90,
              "phosphorus": 42, "potassium": 43, "soil_ph": 6.5, "soil_moisture": 36,
              "temperature": 30, "humidity": 66, "rainfall": 529}
    coastal = recommendation(RecommendationInput(**common, district="Anakapalli", latitude=17.69, longitude=83.003))
    inland = recommendation(RecommendationInput(**common, district="Kurnool", latitude=15.828, longitude=78.037))
    assert coastal["localSoil"]["referenceDistrict"] != inland["localSoil"]["referenceDistrict"]
    assert coastal["decisionScore"] != inland["decisionScore"]
