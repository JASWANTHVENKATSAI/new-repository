import pandas as pd
from pathlib import Path


# ============================================================
# 1. PROJECT PATH
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "climate"
    / "Dataset_B_Historical_Climate_2015_2025_Point_15_9_80_5.csv"
)


# ============================================================
# 2. LOAD DATA
# ============================================================

print("=" * 80)
print("VALIDATING HISTORICAL DATASET B")
print("=" * 80)

print()
print("Input:")
print(INPUT_FILE)

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset B not found:\n{INPUT_FILE}"
    )

df = pd.read_csv(INPUT_FILE)

df["date"] = pd.to_datetime(df["date"])


# ============================================================
# 3. BASIC INFORMATION
# ============================================================

print()
print("=" * 80)
print("BASIC INFORMATION")
print("=" * 80)

print()
print("Rows:", len(df))

print()
print("Columns:")
print(list(df.columns))


# ============================================================
# 4. DATE RANGE
# ============================================================

print()
print("=" * 80)
print("DATE RANGE")
print("=" * 80)

print("Minimum:", df["date"].min())
print("Maximum:", df["date"].max())

print()
print("Unique dates:", df["date"].nunique())


# ============================================================
# 5. EXPECTED DATE RANGE
# ============================================================

expected_dates = pd.date_range(
    start="2015-01-01",
    end="2025-12-31",
    freq="D"
)

actual_dates = pd.DatetimeIndex(
    df["date"]
).sort_values()

missing_dates = expected_dates.difference(
    actual_dates
)

extra_dates = actual_dates.difference(
    expected_dates
)

print()
print("Expected daily records:")
print(len(expected_dates))

print()
print("Missing dates:")
print(len(missing_dates))

if len(missing_dates) > 0:
    print(missing_dates[:20])

print()
print("Unexpected dates:")
print(len(extra_dates))


# ============================================================
# 6. MISSING VALUES
# ============================================================

print()
print("=" * 80)
print("MISSING VALUE CHECK")
print("=" * 80)

print(df.isna().sum())


# ============================================================
# 7. DUPLICATES
# ============================================================

print()
print("=" * 80)
print("DUPLICATE CHECK")
print("=" * 80)

print("Duplicate complete rows:")
print(df.duplicated().sum())

print()
print("Duplicate date rows:")
print(df.duplicated(subset=["date"]).sum())


# ============================================================
# 8. RAINFALL
# ============================================================

print()
print("=" * 80)
print("RAINFALL CHECK")
print("=" * 80)

negative_rainfall = (
    df["rainfall_mm"] < 0
).sum()

print("Negative rainfall:")
print(negative_rainfall)


# ============================================================
# 9. HUMIDITY
# ============================================================

print()
print("=" * 80)
print("HUMIDITY CHECK")
print("=" * 80)

invalid_humidity = (
    (df["humidity_pct"] < 0)
    |
    (df["humidity_pct"] > 100)
).sum()

print("Invalid humidity:")
print(invalid_humidity)


# ============================================================
# 10. TEMPERATURE
# ============================================================

print()
print("=" * 80)
print("TEMPERATURE CHECK")
print("=" * 80)

invalid_temperature = (
    (df["min_temp_c"] > df["mean_temp_c"])
    |
    (df["mean_temp_c"] > df["max_temp_c"])
).sum()

print(
    "Rows violating "
    "min <= mean <= max:"
)

print(invalid_temperature)


# ============================================================
# 11. LOCATION
# ============================================================

print()
print("=" * 80)
print("LOCATION CHECK")
print("=" * 80)

print(
    "Unique latitude values:",
    df["latitude"].nunique()
)

print(
    "Unique longitude values:",
    df["longitude"].nunique()
)

print()
print("Latitude:")
print(df["latitude"].unique())

print()
print("Longitude:")
print(df["longitude"].unique())


# ============================================================
# 12. SUMMARY
# ============================================================

print()
print("=" * 80)
print("SUMMARY")
print("=" * 80)

print(
    df[
        [
            "rainfall_mm",
            "min_temp_c",
            "max_temp_c",
            "mean_temp_c",
            "humidity_pct"
        ]
    ].describe()
)


# ============================================================
# 13. FINAL RESULT
# ============================================================

all_checks_passed = (
    len(missing_dates) == 0
    and len(extra_dates) == 0
    and df.isna().sum().sum() == 0
    and df.duplicated().sum() == 0
    and df.duplicated(subset=["date"]).sum() == 0
    and negative_rainfall == 0
    and invalid_humidity == 0
    and invalid_temperature == 0
)

print()
print("=" * 80)

if all_checks_passed:

    print("DATASET B ONE-POINT VALIDATION: PASSED")

else:

    print("DATASET B ONE-POINT VALIDATION: FAILED")

print("=" * 80)