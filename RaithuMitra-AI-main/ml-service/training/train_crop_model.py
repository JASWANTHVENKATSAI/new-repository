"""Run `python training/train_crop_model.py` from ml-service to retrain model artifacts."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from app.model_store import CropModelStore

store = CropModelStore()
store.train()
print(store.metadata)
