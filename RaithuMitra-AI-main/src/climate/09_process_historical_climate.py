import xarray as xr
import pandas as pd
import numpy as np
from pathlib import Path


# ============================================================
# 1. PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

HISTORICAL_FOLDER = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "climate"
    / "raw"
    / "historical"
)

OUTPUT_FOLDER = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "climate"
)

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

TEMPERATURE_FILE = HISTORICAL_FOLDER / "historical_file_1.nc"
PRECIPITATION_FILE = HISTORICAL_FOLDER / "historical_file_2.nc"

OUTPUT_FILE = (
    OUTPUT_FOLDER
    / "Dataset_B_Historical_Climate_2015_2025_Point_15_9_80_5.csv"
)


# ============================================================
# 2. PRINT PATHS
# ============================================================

print("=" * 80)
print("PROCESSING HISTORICAL ERA5-LAND CLIMATE DATA")
print("=" * 80)

print()
print("Project root:")
print(PROJECT_ROOT)

print()
print("Historical folder:")
print(HISTORICAL_FOLDER)

print()
print("Temperature + dewpoint file:")
print(TEMPERATURE_FILE)

print()
print("Precipitation file:")
print(PRECIPITATION_FILE)

print()
print("Output file:")
print(OUTPUT_FILE)


# ============================================================
# 3. CHECK INPUT FILES
# ============================================================

print()
print("=" * 80)
print("CHECKING INPUT FILES")
print("=" * 80)

if not TEMPERATURE_FILE.exists():
    raise FileNotFoundError(
        f"Temperature file not found:\n{TEMPERATURE_FILE}"
    )

if not PRECIPITATION_FILE.exists():
    raise FileNotFoundError(
        f"Precipitation file not found:\n{PRECIPITATION_FILE}"
    )

print()
print("Both historical files found successfully.")


# ============================================================
# 4. OPEN NETCDF FILES
# ============================================================

print()
print("=" * 80)
print("OPENING NETCDF FILES")
print("=" * 80)

temperature_ds = xr.open_dataset(TEMPERATURE_FILE)
precipitation_ds = xr.open_dataset(PRECIPITATION_FILE)

print()
print("Temperature/dewpoint dataset:")
print(temperature_ds)

print()
print("Precipitation dataset:")
print(precipitation_ds)


# ============================================================
# 5. CHECK REQUIRED VARIABLES
# ============================================================

print()
print("=" * 80)
print("CHECKING REQUIRED VARIABLES")
print("=" * 80)

required_temperature_variables = ["t2m", "d2m"]

for variable in required_temperature_variables:

    if variable not in temperature_ds.data_vars:
        raise ValueError(
            f"Required variable missing from temperature file: {variable}"
        )

    print(variable, "-> FOUND")


if "tp" not in precipitation_ds.data_vars:

    raise ValueError(
        "Required variable tp is missing from precipitation file."
    )

print("tp -> FOUND")


# ============================================================
# 6. IDENTIFY TIME COORDINATE
# ============================================================

print()
print("=" * 80)
print("CHECKING TIME COORDINATES")
print("=" * 80)

if "valid_time" in temperature_ds.coords:
    temperature_time = "valid_time"
else:
    raise ValueError("Temperature file does not contain valid_time.")

if "valid_time" in precipitation_ds.coords:
    precipitation_time = "valid_time"
else:
    raise ValueError("Precipitation file does not contain valid_time.")

print("Temperature time coordinate:", temperature_time)
print("Precipitation time coordinate:", precipitation_time)


# ============================================================
# 7. CHECK TIME RANGES
# ============================================================

print()
print("=" * 80)
print("CHECKING TIME RANGES")
print("=" * 80)

temperature_times = temperature_ds[temperature_time]
precipitation_times = precipitation_ds[precipitation_time]

print()
print("Temperature first:")
print(temperature_times.values[0])

print()
print("Temperature last:")
print(temperature_times.values[-1])

print()
print("Precipitation first:")
print(precipitation_times.values[0])

print()
print("Precipitation last:")
print(precipitation_times.values[-1])

print()
print("Temperature records:")
print(len(temperature_times))

print()
print("Precipitation records:")
print(len(precipitation_times))


# ============================================================
# 8. CHECK TIME ALIGNMENT
# ============================================================

print()
print("=" * 80)
print("CHECKING TIME ALIGNMENT")
print("=" * 80)

if not np.array_equal(
    temperature_times.values,
    precipitation_times.values
):

    raise ValueError(
        "Temperature and precipitation time grids do not match."
    )

print("Time grid: MATCH")


# ============================================================
# 9. CHECK LOCATION
# ============================================================

print()
print("=" * 80)
print("CHECKING LOCATION")
print("=" * 80)

latitude = float(temperature_ds["latitude"].values)
longitude = float(temperature_ds["longitude"].values)

print("Latitude:", latitude)
print("Longitude:", longitude)

print()
print("Expected current point:")
print("Latitude approximately 15.9")
print("Longitude approximately 80.5")


# ============================================================
# 10. EXTRACT VARIABLES
# ============================================================

print()
print("=" * 80)
print("EXTRACTING VARIABLES")
print("=" * 80)

t2m = temperature_ds["t2m"]
d2m = temperature_ds["d2m"]
tp = precipitation_ds["tp"]

print("t2m units:", t2m.attrs.get("units", "Unknown"))
print("d2m units:", d2m.attrs.get("units", "Unknown"))
print("tp units:", tp.attrs.get("units", "Unknown"))


# ============================================================
# 11. CONVERT KELVIN TO CELSIUS
# ============================================================

print()
print("=" * 80)
print("CONVERTING TEMPERATURE")
print("=" * 80)

t2m_c = t2m - 273.15
d2m_c = d2m - 273.15

print("t2m converted from Kelvin to Celsius.")
print("d2m converted from Kelvin to Celsius.")


# ============================================================
# 12. CALCULATE RELATIVE HUMIDITY
# ============================================================

print()
print("=" * 80)
print("CALCULATING RELATIVE HUMIDITY")
print("=" * 80)

# Magnus formula
# T = air temperature in Celsius
# Td = dewpoint temperature in Celsius

temperature_term = (
    17.625 * t2m_c
) / (
    243.04 + t2m_c
)

dewpoint_term = (
    17.625 * d2m_c
) / (
    243.04 + d2m_c
)

relative_humidity = (
    100.0
    * np.exp(dewpoint_term)
    / np.exp(temperature_term)
)

# Keep humidity within physical range
relative_humidity = relative_humidity.clip(
    min=0,
    max=100
)

print("Relative humidity calculated.")
print("Humidity limited to 0–100 percent.")


# ============================================================
# 13. PROCESS PRECIPITATION
# ============================================================

print()
print("=" * 80)
print("PROCESSING PRECIPITATION")
print("=" * 80)

# The inspected tp variable is in metres.
# Convert metres to millimetres.

rainfall_mm = tp * 1000.0

# Prevent tiny negative floating-point values.
rainfall_mm = rainfall_mm.clip(min=0)

print("Precipitation converted:")
print("metres -> millimetres")


# ============================================================
# 14. CREATE DAILY DATA
# ============================================================

print()
print("=" * 80)
print("CREATING DAILY CLIMATE DATA")
print("=" * 80)

daily_min_temp = (
    t2m_c
    .resample({temperature_time: "1D"})
    .min()
)

daily_max_temp = (
    t2m_c
    .resample({temperature_time: "1D"})
    .max()
)

daily_mean_temp = (
    t2m_c
    .resample({temperature_time: "1D"})
    .mean()
)

daily_rainfall = (
    rainfall_mm
    .resample({precipitation_time: "1D"})
    .sum()
)

daily_humidity = (
    relative_humidity
    .resample({temperature_time: "1D"})
    .mean()
)

print("Daily minimum temperature: DONE")
print("Daily maximum temperature: DONE")
print("Daily mean temperature: DONE")
print("Daily rainfall: DONE")
print("Daily mean humidity: DONE")


# ============================================================
# 15. CONVERT TO DATAFRAME
# ============================================================

print()
print("=" * 80)
print("CREATING DAILY DATAFRAME")
print("=" * 80)

df_temperature = pd.DataFrame(
    {
        "date": daily_mean_temp[temperature_time].values,
        "latitude": latitude,
        "longitude": longitude,
        "rainfall_mm": daily_rainfall.values,
        "min_temp_c": daily_min_temp.values,
        "max_temp_c": daily_max_temp.values,
        "mean_temp_c": daily_mean_temp.values,
        "humidity_pct": daily_humidity.values,
    }
)


# ============================================================
# 16. CONVERT DATE
# ============================================================

df_temperature["date"] = pd.to_datetime(
    df_temperature["date"]
).dt.date


# ============================================================
# 17. SORT DATA
# ============================================================

df_temperature = df_temperature.sort_values(
    by=["date"]
).reset_index(drop=True)


# ============================================================
# 18. ROUND NUMERICAL VALUES
# ============================================================

df_temperature["latitude"] = df_temperature["latitude"].round(4)
df_temperature["longitude"] = df_temperature["longitude"].round(4)

df_temperature["rainfall_mm"] = (
    df_temperature["rainfall_mm"].round(4)
)

df_temperature["min_temp_c"] = (
    df_temperature["min_temp_c"].round(4)
)

df_temperature["max_temp_c"] = (
    df_temperature["max_temp_c"].round(4)
)

df_temperature["mean_temp_c"] = (
    df_temperature["mean_temp_c"].round(4)
)

df_temperature["humidity_pct"] = (
    df_temperature["humidity_pct"].round(4)
)


# ============================================================
# 19. DISPLAY DATAFRAME INFORMATION
# ============================================================

print()
print("=" * 80)
print("DATAFRAME INFORMATION")
print("=" * 80)

print()
print("Rows:")
print(len(df_temperature))

print()
print("Columns:")
print(list(df_temperature.columns))

print()
print("First 10 rows:")
print(df_temperature.head(10).to_string(index=False))


# ============================================================
# 20. DATE CHECK
# ============================================================

print()
print("=" * 80)
print("CHECKING DATES")
print("=" * 80)

print()
print("Minimum date:")
print(df_temperature["date"].min())

print()
print("Maximum date:")
print(df_temperature["date"].max())

print()
print("Unique dates:")
print(df_temperature["date"].nunique())


# ============================================================
# 21. MISSING VALUE CHECK
# ============================================================

print()
print("=" * 80)
print("MISSING VALUE CHECK")
print("=" * 80)

missing_values = df_temperature.isna().sum()

print(missing_values)

if missing_values.sum() == 0:
    print()
    print("MISSING VALUE CHECK: PASSED")
else:
    print()
    print("MISSING VALUE CHECK: FAILED")


# ============================================================
# 22. DUPLICATE CHECK
# ============================================================

print()
print("=" * 80)
print("DUPLICATE CHECK")
print("=" * 80)

duplicate_rows = df_temperature.duplicated().sum()

print("Duplicate rows:")
print(duplicate_rows)

if duplicate_rows == 0:
    print("DUPLICATE CHECK: PASSED")
else:
    print("DUPLICATE CHECK: FAILED")


# ============================================================
# 23. RAINFALL CHECK
# ============================================================

print()
print("=" * 80)
print("RAINFALL CHECK")
print("=" * 80)

negative_rainfall = (
    df_temperature["rainfall_mm"] < 0
).sum()

print("Negative rainfall values:")
print(negative_rainfall)


# ============================================================
# 24. HUMIDITY CHECK
# ============================================================

print()
print("=" * 80)
print("HUMIDITY CHECK")
print("=" * 80)

invalid_humidity = (
    (df_temperature["humidity_pct"] < 0)
    |
    (df_temperature["humidity_pct"] > 100)
).sum()

print("Invalid humidity values:")
print(invalid_humidity)


# ============================================================
# 25. TEMPERATURE LOGIC CHECK
# ============================================================

print()
print("=" * 80)
print("TEMPERATURE CHECK")
print("=" * 80)

invalid_temperature = (
    (df_temperature["min_temp_c"]
     > df_temperature["mean_temp_c"])
    |
    (df_temperature["mean_temp_c"]
     > df_temperature["max_temp_c"])
).sum()

print(
    "Rows where min <= mean <= max is violated:"
)
print(invalid_temperature)


# ============================================================
# 26. SUMMARY STATISTICS
# ============================================================

print()
print("=" * 80)
print("SUMMARY STATISTICS")
print("=" * 80)

print(
    df_temperature[
        [
            "rainfall_mm",
            "min_temp_c",
            "max_temp_c",
            "mean_temp_c",
            "humidity_pct",
        ]
    ].describe()
)


# ============================================================
# 27. SAVE CSV
# ============================================================

print()
print("=" * 80)
print("SAVING DATASET B - ONE POINT TEST")
print("=" * 80)

df_temperature.to_csv(
    OUTPUT_FILE,
    index=False
)

print()
print("Dataset B saved successfully.")

print()
print(OUTPUT_FILE)


# ============================================================
# 28. CLOSE NETCDF FILES
# ============================================================

temperature_ds.close()
precipitation_ds.close()


# ============================================================
# 29. COMPLETED
# ============================================================

print()
print("=" * 80)
print("ONE-POINT HISTORICAL PROCESSING COMPLETED")
print("=" * 80)