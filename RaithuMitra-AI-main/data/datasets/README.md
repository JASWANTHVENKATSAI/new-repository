# AgriSetu dataset staging

`yield_training_template.csv` is an intentionally empty schema template. It is not synthetic training data and is never loaded by the running service. Populate it only with traceable official or licensed observations that include an observed yield in tonnes/hectare and aligned crop, geography, season/year, weather, soil, Sentinel-2 and Sentinel-1 feature references. A yield model should be enabled only after grouped, leakage-safe chronological validation.

The running application uses the existing real project datasets documented in `docs/data-register.md` and exposes their provenance through `GET /api/data/sources`.
