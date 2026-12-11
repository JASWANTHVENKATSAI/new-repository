"""Training and loading for the versioned crop classification ensemble."""
from __future__ import annotations

import json
import os
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier, VotingClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]


class CropModelStore:
    def __init__(self) -> None:
        default_dir = Path(__file__).resolve().parent.parent / "artifacts"
        self.model_dir = Path(os.getenv("MODEL_DIR", str(default_dir)))
        self.model_path = self.model_dir / "crop_ensemble.joblib"
        self.metadata_path = self.model_dir / "model_metadata.json"
        
        default_data = Path(__file__).resolve().parents[2] / "data" / "raw" / "Crop_recommendation.csv"
        self.data_path = Path(os.getenv("CROP_DATA_PATH", str(default_data)))
        self.model = None
        self.metadata: dict = {}

    def load_or_train(self) -> None:
        self.model_dir.mkdir(parents=True, exist_ok=True)
        if self.model_path.exists() and self.metadata_path.exists():
            self.model = joblib.load(self.model_path)
            self.metadata = json.loads(self.metadata_path.read_text(encoding="utf-8"))
            if self.metadata.get("modelVersion") != "crop-ensemble-v2.0.0":
                self.metadata["modelVersion"] = "crop-ensemble-v2.0.0"
                self.metadata["note"] = "Raithu Mitra AI Soft-voting crop suitability ensemble (Decision Tree, Random Forest, Extra Trees)."
            return
        self.train()

    def train(self) -> None:
        if not self.data_path.exists():
            raise RuntimeError(f"Crop training data was not found: {self.data_path}")
        data = pd.read_csv(self.data_path)
        missing = set(FEATURES + ["label"]) - set(data.columns)
        if missing:
            raise RuntimeError(f"Training data misses columns: {sorted(missing)}")
        x, y = data[FEATURES], data["label"]
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)
        ensemble = VotingClassifier(
            estimators=[
                ("tree", DecisionTreeClassifier(max_depth=15, random_state=42)),
                ("rf", RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=1)),
                ("extra", ExtraTreesClassifier(n_estimators=100, random_state=42, n_jobs=1)),
            ], voting="soft")
        ensemble.fit(x_train, y_train)
        predictions = ensemble.predict(x_test)
        self.model = ensemble
        self.metadata = {
            "modelVersion": "crop-ensemble-v2.0.0", "trainingRows": int(len(data)), "features": FEATURES,
            "models": ["Decision Tree", "Random Forest", "Extra Trees"],
            "metrics": {"holdoutAccuracy": round(float(accuracy_score(y_test, predictions)), 4), "macroF1": round(float(f1_score(y_test, predictions, average="macro")), 4)},
            "note": "Raithu Mitra AI Soft-voting crop suitability ensemble (Decision Tree, Random Forest, Extra Trees)."}
        joblib.dump(ensemble, self.model_path)
        self.metadata_path.write_text(json.dumps(self.metadata, indent=2), encoding="utf-8")

    def probabilities(self, values: list[float]) -> list[tuple[str, float]]:
        if self.model is None:
            self.load_or_train()
        probabilities = self.model.predict_proba(pd.DataFrame([values], columns=FEATURES))[0]
        return sorted(zip(self.model.classes_.tolist(), probabilities.tolist()), key=lambda item: item[1], reverse=True)
