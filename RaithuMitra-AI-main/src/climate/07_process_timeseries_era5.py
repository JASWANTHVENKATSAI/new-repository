# ============================================================
# 07_process_timeseries_era5.py
# ============================================================
# Purpose:
# Process ERA5-Land hourly time-series NetCDF files
# into daily climate data for March 2025.
#
# Inputs:
#   1. 2m temperature NetCDF
#   2. precipitation NetCDF
#
# Required variables:
#   t2m = 2 metre temperature
#   d2m = 2 metre dewpoint temperature
#   tp  = total precipitation
#
# Final columns:
#   date
#   latitude
#   longitude
#   rainfall_mm
#   min_temp_c
#   max_temp_c
#   mean_temp_c
#   humidity_pct
# ============================================================


import os
import numpy as np
import pandas as pd
import xarray as xr


# ============================================================
# 1. PROJECT PATHS
# ============================================================

PROJECT_ROOT = r"D:\Projects\CropRecommendationSystem"

RAW_CLIMATE_DIR = os.path.join(
    PROJECT_ROOT,
    "data",
    "raw",
    "climate",
    "raw"
)

PROCESSED_CLIMATE_DIR = os.path.join(
    PROJECT_ROOT,
    "data",
    "raw",
    "climate",
    "processed"
)


# ============================================================
# 2. CHANGE THESE TWO FILE NAMES
# ============================================================
#
# IMPORTANT:
# Put the actual names of your downloaded files here.
#
# Recommended:
#
# era5_land_march_2025_t2m.nc
# era5_land_march_2025_tp.nc
#
# Rename your downloaded files to these names if possible.
# ============================================================

TEMPERATURE_FILE = os.path.join(
    RAW_CLIMATE_DIR,
    "era5_land_march_2025_t2m.nc"
)

PRECIPITATION_FILE = os.path.join(
    RAW_CLIMATE_DIR,
    "era5_land_march_2025_tp.nc"
)


# ============================================================
# 3. FINAL OUTPUT
# ============================================================

OUTPUT_FILE = os.path.join(
    PROCESSED_CLIMATE_DIR,
    "Dataset_B_AP_Historical_Climate_March_2025.csv"
)


# ============================================================
# 4. CREATE OUTPUT DIRECTORY
# ============================================================

os.makedirs(PROCESSED_CLIMATE_DIR, exist_ok=True)


# ============================================================
# 5. CHECK INPUT FILES
# ============================================================

print("=" * 70)
print("CHECKING INPUT FILES")
print("=" * 70)

if not os.path.exists(TEMPERATURE_FILE):
    print()
    print("ERROR: Temperature file not found.")
    print()
    print("Expected:")
    print(TEMPERATURE_FILE)
    print()
    print("Check the file name in the script.")
    raise FileNotFoundError(TEMPERATURE_FILE)


if not os.path.exists(PRECIPITATION_FILE):
    print()
    print("ERROR: Precipitation file not found.")
    print()
    print("Expected:")
    print(PRECIPITATION_FILE)
    print()
    print("Check the file name in the script.")
    raise FileNotFoundError(PRECIPITATION_FILE)


print("Temperature file:")
print(TEMPERATURE_FILE)

print()

print("Precipitation file:")
print(PRECIPITATION_FILE)


# ============================================================
# 6. OPEN BOTH NETCDF FILES
# ============================================================

print()
print("=" * 70)
print("OPENING NETCDF FILES")
print("=" * 70)

temperature_ds = xr.open_dataset(TEMPERATURE_FILE)

precipitation_ds = xr.open_dataset(PRECIPITATION_FILE)


# ============================================================
# 7. DISPLAY DATASET INFORMATION
# ============================================================

print()
print("TEMPERATURE DATASET")
print("-" * 70)
print(temperature_ds)

print()
print("PRECIPITATION DATASET")
print("-" * 70)
print(precipitation_ds)


# ============================================================
# 8. PRINT VARIABLES
# ============================================================

print()
print("=" * 70)
print("AVAILABLE VARIABLES")
print("=" * 70)

print()
print("Temperature file variables:")
print(list(temperature_ds.data_vars))

print()
print("Precipitation file variables:")
print(list(precipitation_ds.data_vars))


# ============================================================
# 9. CHECK REQUIRED VARIABLES
# ============================================================

print()
print("=" * 70)
print("CHECKING REQUIRED VARIABLES")
print("=" * 70)


# Search for temperature
if "t2m" not in temperature_ds.data_vars:
    print()
    print("ERROR: t2m was not found in the temperature file.")
    print("Available variables:")
    print(list(temperature_ds.data_vars))
    raise ValueError("Required variable t2m not found.")


# Search for dewpoint
if "d2m" not in temperature_ds.data_vars:

    print()
    print("=" * 70)
    print("IMPORTANT: d2m IS MISSING")
    print("=" * 70)

    print()
    print("Your temperature file does not contain:")
    print("d2m = 2 metre dewpoint temperature")

    print()
    print("Available temperature variables:")
    print(list(temperature_ds.data_vars))

    print()
    print("Humidity cannot be calculated without d2m.")

    print()
    print("You need another ERA5-Land download containing:")
    print("2 metre dewpoint temperature")

    print()
    print("Required climate variables are:")
    print("t2m = air temperature")
    print("d2m = dewpoint temperature")
    print("tp  = precipitation")

    print()
    print("Surface pressure (sp) cannot replace d2m.")

    print()
    print("STOPPING HERE.")
    print("Download d2m first, then run this script again.")

    temperature_ds.close()
    precipitation_ds.close()

    raise ValueError("Required variable d2m not found.")


# Search for precipitation
if "tp" not in precipitation_ds.data_vars:

    print()
    print("ERROR: tp was not found in precipitation file.")

    print()
    print("Available variables:")
    print(list(precipitation_ds.data_vars))

    temperature_ds.close()
    precipitation_ds.close()

    raise ValueError("Required variable tp not found.")


print()
print("Required variables found successfully.")

print("t2m -> OK")
print("d2m -> OK")
print("tp  -> OK")


# ============================================================
# 10. CHECK COORDINATES
# ============================================================

print()
print("=" * 70)
print("CHECKING COORDINATES")
print("=" * 70)

print()
print("Temperature dimensions:")
print(temperature_ds.dims)

print()
print("Precipitation dimensions:")
print(precipitation_ds.dims)


# ============================================================
# 11. DETERMINE TIME COORDINATE
# ============================================================

def find_time_coordinate(ds):

    possible_names = [
        "valid_time",
        "time"
    ]

    for name in possible_names:

        if name in ds.coords:
            return name

        if name in ds.dims:
            return name

    raise ValueError(
        "Could not find time coordinate. "
        "Expected 'time' or 'valid_time'."
    )


temperature_time_name = find_time_coordinate(
    temperature_ds
)

precipitation_time_name = find_time_coordinate(
    precipitation_ds
)


print()
print("Temperature time coordinate:")
print(temperature_time_name)

print()
print("Precipitation time coordinate:")
print(precipitation_time_name)


# ============================================================
# 12. STANDARDIZE TIME COORDINATE NAME
# ============================================================

if temperature_time_name != "time":

    temperature_ds = temperature_ds.rename(
        {
            temperature_time_name: "time"
        }
    )


if precipitation_time_name != "time":

    precipitation_ds = precipitation_ds.rename(
        {
            precipitation_time_name: "time"
        }
    )


# ============================================================
# 13. CHECK TIME RANGE
# ============================================================

print()
print("=" * 70)
print("TIME RANGE")
print("=" * 70)

print()
print("Temperature start:")
print(temperature_ds.time.values[0])

print()
print("Temperature end:")
print(temperature_ds.time.values[-1])

print()
print("Precipitation start:")
print(precipitation_ds.time.values[0])

print()
print("Precipitation end:")
print(precipitation_ds.time.values[-1])


# ============================================================
# 14. CHECK NUMBER OF HOURS
# ============================================================

temperature_hours = temperature_ds.sizes["time"]

precipitation_hours = precipitation_ds.sizes["time"]

print()
print("=" * 70)
print("NUMBER OF HOURLY RECORDS")
print("=" * 70)

print()
print("Temperature hours:")
print(temperature_hours)

print()
print("Precipitation hours:")
print(precipitation_hours)

print()
print("Expected for March 2025:")
print("744 hours")


if temperature_hours != 744:
    print()
    print("WARNING:")
    print("Temperature file does not contain exactly 744 hours.")


if precipitation_hours != 744:
    print()
    print("WARNING:")
    print("Precipitation file does not contain exactly 744 hours.")


# ============================================================
# 15. CHECK LATITUDE / LONGITUDE
# ============================================================

print()
print("=" * 70)
print("SPATIAL RANGE")
print("=" * 70)


print()
print("Temperature latitude:")
print(
    float(temperature_ds.latitude.min()),
    "to",
    float(temperature_ds.latitude.max())
)

print()
print("Temperature longitude:")
print(
    float(temperature_ds.longitude.min()),
    "to",
    float(temperature_ds.longitude.max())
)


print()
print("Precipitation latitude:")
print(
    float(precipitation_ds.latitude.min()),
    "to",
    float(precipitation_ds.latitude.max())
)

print()
print("Precipitation longitude:")
print(
    float(precipitation_ds.longitude.min()),
    "to",
    float(precipitation_ds.longitude.max())
)


# ============================================================
# 16. CHECK COORDINATES MATCH
# ============================================================

print()
print("=" * 70)
print("CHECKING TEMPERATURE/PRECIPITATION GRID")
print("=" * 70)


temperature_lat = temperature_ds.latitude.values
precipitation_lat = precipitation_ds.latitude.values

temperature_lon = temperature_ds.longitude.values
precipitation_lon = precipitation_ds.longitude.values


if not np.array_equal(
    temperature_lat,
    precipitation_lat
):

    print()
    print("ERROR: Latitude grids do not match.")

    temperature_ds.close()
    precipitation_ds.close()

    raise ValueError("Latitude coordinates do not match.")


if not np.array_equal(
    temperature_lon,
    precipitation_lon
):

    print()
    print("ERROR: Longitude grids do not match.")

    temperature_ds.close()
    precipitation_ds.close()

    raise ValueError("Longitude coordinates do not match.")


if not np.array_equal(
    temperature_ds.time.values,
    precipitation_ds.time.values
):

    print()
    print("ERROR: Time coordinates do not match.")

    temperature_ds.close()
    precipitation_ds.close()

    raise ValueError("Time coordinates do not match.")


print()
print("Latitude grid: MATCH")
print("Longitude grid: MATCH")
print("Time grid: MATCH")


# ============================================================
# 17. EXTRACT VARIABLES
# ============================================================

print()
print("=" * 70)
print("EXTRACTING CLIMATE VARIABLES")
print("=" * 70)


t2m = temperature_ds["t2m"]

d2m = temperature_ds["d2m"]

tp = precipitation_ds["tp"]


# ============================================================
# 18. PRINT UNITS
# ============================================================

print()
print("t2m units:")
print(t2m.attrs.get("units", "unknown"))

print()
print("d2m units:")
print(d2m.attrs.get("units", "unknown"))

print()
print("tp units:")
print(tp.attrs.get("units", "unknown"))


# ============================================================
# 19. KELVIN → CELSIUS
# ============================================================

print()
print("=" * 70)
print("CONVERTING TEMPERATURE")
print("=" * 70)


t2m_c = t2m - 273.15

d2m_c = d2m - 273.15


t2m_c.name = "temperature_c"

d2m_c.name = "dewpoint_c"


print()
print("Temperature converted from Kelvin to Celsius.")


# ============================================================
# 20. CALCULATE RELATIVE HUMIDITY
# ============================================================

print()
print("=" * 70)
print("CALCULATING RELATIVE HUMIDITY")
print("=" * 70)


# Saturation vapour pressure
es = (
    6.112
    * np.exp(
        (17.67 * t2m_c)
        /
        (t2m_c + 243.5)
    )
)


# Actual vapour pressure from dewpoint
e = (
    6.112
    * np.exp(
        (17.67 * d2m_c)
        /
        (d2m_c + 243.5)
    )
)


# Relative humidity
rh = 100 * (e / es)


# Keep RH within physical range
rh = rh.clip(
    min=0,
    max=100
)


rh.name = "humidity_pct"


print()
print("Relative humidity calculated.")


# ============================================================
# 21. CONVERT PRECIPITATION
# ============================================================

print()
print("=" * 70)
print("PROCESSING PRECIPITATION")
print("=" * 70)


# ERA5 precipitation is expected in metres.
# Convert metres → millimetres.

tp_mm = tp * 1000

tp_mm.name = "rainfall_hourly_mm"


print()
print("Hourly precipitation converted:")
print("metres → millimetres")


# ============================================================
# 22. CREATE DAILY VARIABLES
# ============================================================

print()
print("=" * 70)
print("CREATING DAILY CLIMATE DATA")
print("=" * 70)


daily_min_temp = t2m_c.resample(
    time="1D"
).min()


daily_max_temp = t2m_c.resample(
    time="1D"
).max()


daily_mean_temp = t2m_c.resample(
    time="1D"
).mean()


daily_rainfall = tp_mm.resample(
    time="1D"
).sum()


daily_humidity = rh.resample(
    time="1D"
).mean()


# Rename variables

daily_min_temp.name = "min_temp_c"

daily_max_temp.name = "max_temp_c"

daily_mean_temp.name = "mean_temp_c"

daily_rainfall.name = "rainfall_mm"

daily_humidity.name = "humidity_pct"


print()
print("Daily minimum temperature: DONE")
print("Daily maximum temperature: DONE")
print("Daily mean temperature: DONE")
print("Daily rainfall: DONE")
print("Daily mean humidity: DONE")


# ============================================================
# 23. CREATE ONE DAILY DATASET
# ============================================================

print()
print("=" * 70)
print("CREATING DAILY DATASET")
print("=" * 70)


daily_dataset = xr.Dataset(
    {
        "rainfall_mm": daily_rainfall,
        "min_temp_c": daily_min_temp,
        "max_temp_c": daily_max_temp,
        "mean_temp_c": daily_mean_temp,
        "humidity_pct": daily_humidity
    }
)


print()
print(daily_dataset)


# ============================================================
# 24. CONVERT TO PANDAS DATAFRAME
# ============================================================

print()
print("=" * 70)
print("CONVERTING TO PANDAS")
print("=" * 70)


df = (
    daily_dataset
    .to_dataframe()
    .reset_index()
)


# ============================================================
# 25. RENAME DATE COLUMN
# ============================================================

df["date"] = pd.to_datetime(
    df["time"]
).dt.date


df = df.drop(
    columns=["time"]
)


# ============================================================
# 26. ORDER COLUMNS
# ============================================================

df = df[
    [
        "date",
        "latitude",
        "longitude",
        "rainfall_mm",
        "min_temp_c",
        "max_temp_c",
        "mean_temp_c",
        "humidity_pct"
    ]
]


# ============================================================
# 27. SORT DATA
# ============================================================

df = df.sort_values(
    by=[
        "date",
        "latitude",
        "longitude"
    ]
).reset_index(
    drop=True
)


# ============================================================
# 28. BASIC INFORMATION
# ============================================================

print()
print("=" * 70)
print("DATAFRAME INFORMATION")
print("=" * 70)

print()
print("Rows:")
print(len(df))

print()
print("Columns:")
print(list(df.columns))

print()
print("First 10 rows:")
print(df.head(10))


# ============================================================
# 29. CHECK DATE RANGE
# ============================================================

print()
print("=" * 70)
print("CHECKING DATES")
print("=" * 70)


print()
print("Minimum date:")
print(df["date"].min())

print()
print("Maximum date:")
print(df["date"].max())

expected_start = pd.to_datetime(
    "2025-03-01"
).date()

expected_end = pd.to_datetime(
    "2025-03-31"
).date()


if df["date"].min() != expected_start:

    print()
    print("WARNING: Minimum date is not 2025-03-01.")


if df["date"].max() != expected_end:

    print()
    print("WARNING: Maximum date is not 2025-03-31.")


# ============================================================
# 30. MISSING VALUES
# ============================================================

print()
print("=" * 70)
print("MISSING VALUE CHECK")
print("=" * 70)


missing_values = df.isna().sum()

print()
print(missing_values)


# ============================================================
# 31. DUPLICATE CHECK
# ============================================================

print()
print("=" * 70)
print("DUPLICATE CHECK")
print("=" * 70)


duplicates = df.duplicated(
    subset=[
        "date",
        "latitude",
        "longitude"
    ]
).sum()


print()
print("Duplicate rows:")
print(duplicates)


# ============================================================
# 32. RAINFALL CHECK
# ============================================================

print()
print("=" * 70)
print("RAINFALL CHECK")
print("=" * 70)


negative_rainfall = (
    df["rainfall_mm"] < 0
).sum()


print()
print("Negative rainfall values:")
print(negative_rainfall)


# ============================================================
# 33. HUMIDITY CHECK
# ============================================================

print()
print("=" * 70)
print("HUMIDITY CHECK")
print("=" * 70)


invalid_humidity = (
    (df["humidity_pct"] < 0)
    |
    (df["humidity_pct"] > 100)
).sum()


print()
print("Invalid humidity values:")
print(invalid_humidity)


# ============================================================
# 34. TEMPERATURE LOGIC CHECK
# ============================================================

print()
print("=" * 70)
print("TEMPERATURE CHECK")
print("=" * 70)


invalid_temperature_order = (
    (df["min_temp_c"] > df["mean_temp_c"])
    |
    (df["mean_temp_c"] > df["max_temp_c"])
).sum()


print()
print(
    "Rows where min <= mean <= max is violated:"
)

print(invalid_temperature_order)


# ============================================================
# 35. EXPECTED DAYS
# ============================================================

print()
print("=" * 70)
print("DAILY RECORD CHECK")
print("=" * 70)


unique_dates = df["date"].nunique()

print()
print("Number of unique dates:")
print(unique_dates)

print()
print("Expected:")
print(31)


# ============================================================
# 36. CHECK GRID POINTS
# ============================================================

unique_latitudes = df["latitude"].nunique()

unique_longitudes = df["longitude"].nunique()

print()
print("Unique latitude points:")
print(unique_latitudes)

print()
print("Unique longitude points:")
print(unique_longitudes)

print()
print("Expected bounding-box grid:")
print("66 latitude × 81 longitude")


# ============================================================
# 37. CHECK ROW COUNT
# ============================================================

expected_rows = (
    unique_latitudes
    *
    unique_longitudes
    *
    unique_dates
)


print()
print("Actual rows:")
print(len(df))

print()
print("Expected rows based on actual grid:")
print(expected_rows)


if len(df) == expected_rows:

    print()
    print("ROW COUNT CHECK: PASSED")

else:

    print()
    print("ROW COUNT CHECK: WARNING")


# ============================================================
# 38. PRINT SUMMARY STATISTICS
# ============================================================

print()
print("=" * 70)
print("SUMMARY STATISTICS")
print("=" * 70)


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
# 39. SAVE PRELIMINARY CSV
# ============================================================

print()
print("=" * 70)
print("SAVING DATASET B")
print("=" * 70)


df.to_csv(
    OUTPUT_FILE,
    index=False
)


print()
print("Dataset B saved successfully.")

print()
print(OUTPUT_FILE)


# ============================================================
# 40. CLOSE NETCDF FILES
# ============================================================

temperature_ds.close()

precipitation_ds.close()


print()
print("=" * 70)
print("PROCESSING COMPLETED")
print("=" * 70)