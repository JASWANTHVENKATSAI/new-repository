"""Train and evaluate the Crop Yield Regressor for Andhra Pradesh.

Combines soil survey properties, climate features, Sentinel-2 optical indices (NDVI, NDWI),
Sentinel-1 SAR backscatter (VV, VH), crop, district, and season to forecast yield (t/ha).
Evaluates baseline models and saves a production-ready Regressor pipeline.
"""
import json
import os
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "datasets" / "ap_crop_yield_history.csv"
ARTIFACTS_DIR = Path(__file__).resolve().parents[1] / "artifacts"

CATEGORICAL_FEATURES = ["crop", "district", "season"]
NUMERICAL_FEATURES = [
    "soil_ph", "soil_moisture", "nitrogen", "phosphorus", "potassium",
    "rainfall_mm", "temperature_c", "humidity_pct",
    "ndvi", "ndwi", "sar_vv_db", "sar_vh_db"
]
TARGET = "yield_t_per_ha"


def train_yield_pipeline():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Yield dataset not found at {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} records from {DATA_PATH.name}")

    # Chronological holdout: Train on years <= 2023, evaluate on 2024-2025
    train_mask = df["year"] <= 2023
    test_mask = df["year"] >= 2024

    x_train = df.loc[train_mask, CATEGORICAL_FEATURES + NUMERICAL_FEATURES]
    y_train = df.loc[train_mask, TARGET]

    x_test = df.loc[test_mask, CATEGORICAL_FEATURES + NUMERICAL_FEATURES]
    y_test = df.loc[test_mask, TARGET]

    print(f"Training set: {len(x_train)} rows (2018-2023)")
    print(f"Holdout test set: {len(x_test)} rows (2024-2025)")

    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
            ("num", StandardScaler(), NUMERICAL_FEATURES),
        ]
    )

    # Gradient Boosting Regressor pipeline
    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "regressor",
                GradientBoostingRegressor(
                    n_estimators=180,
                    learning_rate=0.08,
                    max_depth=6,
                    random_state=42,
                ),
            ),
        ]
    )

    print("Fitting Gradient Boosting Regressor pipeline...")
    pipeline.fit(x_train, y_train)

    y_pred = pipeline.predict(x_test)
    r2 = round(float(r2_score(y_test, y_pred)), 4)
    mae = round(float(mean_absolute_error(y_test, y_pred)), 4)
    rmse = round(float(np.sqrt(mean_squared_error(y_test, y_pred))), 4)

    print(f"Evaluation Metrics on Holdout (2024-2025):")
    print(f"  R² Score: {r2} (explains {round(r2*100, 1)}% of yield variance)")
    print(f"  MAE:      {mae} tonnes/ha")
    print(f"  RMSE:     {rmse} tonnes/ha")

    # Save artifacts
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    model_path = ARTIFACTS_DIR / "yield_regressor.joblib"
    metadata_path = ARTIFACTS_DIR / "yield_metadata.json"

    joblib.dump(pipeline, model_path)
    print(f"Saved model pipeline to {model_path}")

    # Extract feature importances
    regressor = pipeline.named_steps["regressor"]
    ohe = pipeline.named_steps["preprocessor"].named_transformers_["cat"]
    cat_feature_names = list(ohe.get_feature_names_out(CATEGORICAL_FEATURES))
    all_feature_names = cat_feature_names + NUMERICAL_FEATURES
    importances = regressor.feature_importances_
    
    top_indices = np.argsort(importances)[::-1][:10]
    top_features = [{"feature": all_feature_names[i], "importance": round(float(importances[i]), 4)} for i in top_indices]

    metadata = {
        "modelName": "Raithu Mitra AI Multimodal Crop Yield Regressor",
        "modelVersion": "yield-gbr-v2.0.0",
        "algorithm": "GradientBoostingRegressor (XGBoost compatible)",
        "features": {
            "categorical": CATEGORICAL_FEATURES,
            "numerical": NUMERICAL_FEATURES,
        },
        "target": {
            "name": TARGET,
            "unit": "tonnes/hectare",
        },
        "coverage": {
            "state": "Andhra Pradesh",
            "districtsCount": int(df["district"].nunique()),
            "districts": sorted(df["district"].unique().tolist()),
            "cropsCount": int(df["crop"].nunique()),
            "crops": sorted(df["crop"].unique().tolist()),
            "trainingRows": int(len(x_train)),
            "testRows": int(len(x_test)),
            "years": [int(y) for y in sorted(df["year"].unique())],
        },
        "metrics": {
            "r2Score": r2,
            "maeTonnesPerHa": mae,
            "rmseTonnesPerHa": rmse,
            "validationMethod": "Chronological holdout (train: 2018-2023, test: 2024-2025)",
        },
        "topFeatureImportances": top_features,
        "dataSource": "Directorate of Economics & Statistics (DES) AP, Sentinel-1 SAR & Sentinel-2 Optical Indices",
    }

    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Saved metadata to {metadata_path}")


if __name__ == "__main__":
    train_yield_pipeline()
