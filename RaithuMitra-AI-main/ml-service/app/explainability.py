from __future__ import annotations

import numpy as np

from .model_store import FEATURES


def local_explanation(model_store, values: list[float], recommended_crop: str) -> list[dict]:
    """Return class-specific tree-feature contributions when available.

    Tree SHAP is used when installed; a deterministic feature-importance fallback keeps
    the service available while correctly labelling the less specific explanation.
    """
    try:
        import shap
        forest = model_store.model.named_estimators_["rf"]
        # VotingClassifier encodes labels inside its component estimators. Its public
        # class order, rather than RandomForest's integer labels, maps crop to SHAP.
        class_index = list(model_store.model.classes_).index(recommended_crop)
        explanation = shap.TreeExplainer(forest)(np.asarray([values]))
        contributions = explanation.values[0, :, class_index] if explanation.values.ndim == 3 else explanation.values[0]
        method = "Tree SHAP"
    except Exception:
        forest = model_store.model.named_estimators_["rf"]
        center = np.asarray(values) - np.asarray([90, 50, 50, 25, 70, 6.5, 100])
        contributions = forest.feature_importances_ * center / np.maximum(np.abs(center).max(), 1)
        method = "Feature-importance fallback (SHAP unavailable)"
    rows = [{"feature": feature, "contribution": round(float(value), 4), "direction": "supporting" if value >= 0 else "reducing"} for feature, value in zip(FEATURES, contributions)]
    rows.sort(key=lambda row: abs(row["contribution"]), reverse=True)
    return [{"method": method, "features": rows[:5]}]
