import os
import numpy as np
import pandas as pd
import xarray as xr


# ============================================================
# STEP 1 — FILE PATHS
# ============================================================

INPUT_FILE = (
    r"D:\Projects\CropRecommendationSystem"
    r"\data\raw\climate\raw\data_0.nc"
)

OUTPUT_DIR = (
    r"D:\Projects\CropRecommendationSystem"
    r"\data\raw\climate\processed"
)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "Dataset_B_AP_Historical_Climate_2020.csv"
)


# ============================================================
# STEP 2 — CREATE OUTPUT DIRECTORY
# ============================================================

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ============================================================
# STEP 3 — OPEN ERA5-LAND FILE
# ============================================================

print("=" * 70)
print("OPENING ERA5-LAND FILE")
print("=" * 70)

print("Input file:")
print(INPUT_FILE)

ds = xr.open_dataset(INPUT_FILE)

print("\nDataset opened successfully.")


# ============================================================
# STEP 4 — DISPLAY BASIC INFORMATION
# ============================================================

print("\n" + "=" * 70)
print("DATASET INFORMATION")
print("=" * 70)

print(ds)


# ============================================================
# STEP 5 — FIND TIME COORDINATE
# ============================================================

print("\n" + "=" * 70)
print("SEARCHING FOR TIME COORDINATE")
print("=" * 70)

time_candidates = [
    "time",
    "valid_time",
    "date"
]

time_name = None

for name in time_candidates:

    if name in ds.coords:
        time_name = name
        break

    if name in ds.dims:
        time_name = name
        break


if time_name is None:
    raise ValueError(
        "Could not find a time coordinate. "
        "Run 03_check_era5_structure.py and inspect the dataset."
    )


print("Time coordinate:", time_name)


# ============================================================
# STEP 6 — FIND LATITUDE
# ============================================================

latitude_candidates = [
    "latitude",
    "lat"
]

latitude_name = None

for name in latitude_candidates:

    if name in ds.coords:
        latitude_name = name
        break

    if name in ds.dims:
        latitude_name = name
        break


if latitude_name is None:
    raise ValueError(
        "Could not find latitude coordinate."
    )


print("Latitude coordinate:", latitude_name)


# ============================================================
# STEP 7 — FIND LONGITUDE
# ============================================================

longitude_candidates = [
    "longitude",
    "lon"
]

longitude_name = None

for name in longitude_candidates:

    if name in ds.coords:
        longitude_name = name
        break

    if name in ds.dims:
        longitude_name = name
        break


if longitude_name is None:
    raise ValueError(
        "Could not find longitude coordinate."
    )


print("Longitude coordinate:", longitude_name)


# ============================================================
# STEP 8 — DISPLAY COORDINATE RANGES
# ============================================================

print("\n" + "=" * 70)
print("COORDINATE RANGES")
print("=" * 70)

latitude_values = ds[latitude_name].values
longitude_values = ds[longitude_name].values
time_values = ds[time_name].values

print(
    "Latitude:",
    float(np.min(latitude_values)),
    "to",
    float(np.max(latitude_values))
)

print(
    "Longitude:",
    float(np.min(longitude_values)),
    "to",
    float(np.max(longitude_values))
)

print(
    "First time:",
    time_values[0]
)

print(
    "Last time:",
    time_values[-1]
)

print(
    "Number of time records:",
    len(time_values)
)


# ============================================================
# STEP 9 — SEARCH FOR CLIMATE VARIABLES
# ============================================================

print("\n" + "=" * 70)
print("SEARCHING FOR CLIMATE VARIABLES")
print("=" * 70)

print("\nAvailable variables:")

for variable_name in ds.data_vars:
    print(" -", variable_name)


# ============================================================
# STEP 10 — FUNCTION TO FIND VARIABLES
# ============================================================

def find_variable(dataset, possible_names, description):

    for name in possible_names:

        if name in dataset.data_vars:
            print(
                f"{description} found as: {name}"
            )
            return dataset[name]

    raise ValueError(
        f"\nCould not find {description}.\n"
        f"Available variables are:\n"
        f"{list(dataset.data_vars)}\n\n"
        f"Please send me this output so we can "
        f"identify the correct variable."
    )


# ============================================================
# STEP 11 — FIND 2M TEMPERATURE
# ============================================================

temperature = find_variable(
    ds,
    [
        "t2m",
        "2m_temperature",
        "temperature_2m",
        "2m_temperature_mean"
    ],
    "2m temperature"
)


# ============================================================
# STEP 12 — FIND 2M DEWPOINT
# ============================================================

dewpoint = find_variable(
    ds,
    [
        "d2m",
        "2m_dewpoint_temperature",
        "dewpoint_2m",
        "2m_dewpoint"
    ],
    "2m dewpoint temperature"
)


# ============================================================
# STEP 13 — FIND TOTAL PRECIPITATION
# ============================================================

precipitation = find_variable(
    ds,
    [
        "tp",
        "total_precipitation",
        "precipitation",
        "total_precipitation_hourly"
    ],
    "total precipitation"
)


# ============================================================
# STEP 14 — PRINT VARIABLE METADATA
# ============================================================

print("\n" + "=" * 70)
print("VARIABLE METADATA")
print("=" * 70)

print("\nTemperature:")
print(temperature)

print("\nTemperature units:")
print(temperature.attrs.get("units"))

print("\nDewpoint:")
print(dewpoint)

print("\nDewpoint units:")
print(dewpoint.attrs.get("units"))

print("\nPrecipitation:")
print(precipitation)

print("\nPrecipitation units:")
print(precipitation.attrs.get("units"))

print("\nPrecipitation long name:")
print(precipitation.attrs.get("long_name"))


# ============================================================
# STEP 15 — CONVERT TEMPERATURE FROM KELVIN TO CELSIUS
# ============================================================

print("\n" + "=" * 70)
print("CONVERTING TEMPERATURE")
print("=" * 70)

temperature_c = temperature - 273.15

dewpoint_c = dewpoint - 273.15

print("Temperature converted from Kelvin to Celsius.")


# ============================================================
# STEP 16 — CALCULATE RELATIVE HUMIDITY
# ============================================================

print("\n" + "=" * 70)
print("CALCULATING RELATIVE HUMIDITY")
print("=" * 70)


def saturation_vapor_pressure(temp_c):
    """
    Magnus formula for saturation vapor pressure.
    Temperature is in Celsius.
    """

    return 6.112 * np.exp(
        (17.67 * temp_c)
        /
        (temp_c + 243.5)
    )


es = saturation_vapor_pressure(
    temperature_c
)

e = saturation_vapor_pressure(
    dewpoint_c
)

humidity = 100 * (e / es)

# Keep RH within physical limits.
humidity = humidity.clip(
    min=0,
    max=100
)

print("Relative humidity calculated.")


# ============================================================
# STEP 17 — CHECK PRECIPITATION UNITS
# ============================================================

print("\n" + "=" * 70)
print("CHECKING PRECIPITATION")
print("=" * 70)

precipitation_units = precipitation.attrs.get(
    "units"
)

print(
    "Detected precipitation units:",
    precipitation_units
)


# ============================================================
# STEP 18 — CONVERT PRECIPITATION TO MILLIMETRES
# ============================================================

if precipitation_units in ["m", "metres", "meter", "metre"]:

    precipitation_mm = precipitation * 1000

    print(
        "Precipitation converted from metres to millimetres."
    )

elif precipitation_units in ["mm", "millimetres", "millimeter", "millimetre"]:

    precipitation_mm = precipitation

    print(
        "Precipitation is already in millimetres."
    )

else:

    raise ValueError(
        "\nUnknown precipitation unit: "
        + str(precipitation_units)
        + "\n\nDo NOT continue.\n"
        "Send me the precipitation metadata from "
        "03_check_era5_structure.py."
    )


# ============================================================
# STEP 19 — CREATE DAILY TEMPERATURE VALUES
# ============================================================

print("\n" + "=" * 70)
print("CREATING DAILY CLIMATE VALUES")
print("=" * 70)

daily_min_temp = temperature_c.resample(
    {time_name: "1D"}
).min()

daily_max_temp = temperature_c.resample(
    {time_name: "1D"}
).max()

daily_mean_temp = temperature_c.resample(
    {time_name: "1D"}
).mean()


# ============================================================
# STEP 20 — DAILY RAINFALL
# ============================================================

daily_rainfall = precipitation_mm.resample(
    {time_name: "1D"}
).sum()


# ============================================================
# STEP 21 — DAILY HUMIDITY
# ============================================================

daily_humidity = humidity.resample(
    {time_name: "1D"}
).mean()


print("Daily temperature calculated.")
print("Daily rainfall calculated.")
print("Daily humidity calculated.")


# ============================================================
# STEP 22 — COMBINE DAILY VARIABLES
# ============================================================

daily_dataset = xr.Dataset(
    {
        "rainfall_mm": daily_rainfall,
        "min_temp_c": daily_min_temp,
        "max_temp_c": daily_max_temp,
        "mean_temp_c": daily_mean_temp,
        "humidity_pct": daily_humidity
    }
)


# ============================================================
# STEP 23 — CONVERT XARRAY TO PANDAS DATAFRAME
# ============================================================

print("\n" + "=" * 70)
print("CONVERTING TO PANDAS DATAFRAME")
print("=" * 70)

df = daily_dataset.to_dataframe().reset_index()

print(
    "DataFrame created successfully."
)

print(
    "Rows:",
    len(df)
)

print(
    "Columns:",
    list(df.columns)
)


# ============================================================
# STEP 24 — RENAME TIME COLUMN
# ============================================================

if time_name != "date":

    df = df.rename(
        columns={
            time_name: "date"
        }
    )


# ============================================================
# STEP 25 — STANDARDIZE COLUMN NAMES
# ============================================================

df = df.rename(
    columns={
        latitude_name: "latitude",
        longitude_name: "longitude"
    }
)


# ============================================================
# STEP 26 — CONVERT DATE
# ============================================================

df["date"] = pd.to_datetime(
    df["date"]
)


# ============================================================
# STEP 27 — KEEP ONLY EXPECTED COLUMNS
# ============================================================

expected_columns = [
    "date",
    "latitude",
    "longitude",
    "rainfall_mm",
    "min_temp_c",
    "max_temp_c",
    "mean_temp_c",
    "humidity_pct"
]

df = df[
    expected_columns
]


# ============================================================
# STEP 28 — SORT DATA
# ============================================================

df = df.sort_values(
    by=[
        "date",
        "latitude",
        "longitude"
    ]
)


# ============================================================
# STEP 29 — BASIC DATA QUALITY CHECKS
# ============================================================

print("\n" + "=" * 70)
print("DATA QUALITY CHECKS")
print("=" * 70)

print("\nMissing values:")
print(df.isna().sum())

print(
    "\nDuplicate rows:",
    df.duplicated().sum()
)

print(
    "\nNegative rainfall values:",
    (df["rainfall_mm"] < 0).sum()
)

print(
    "\nHumidity below 0:",
    (df["humidity_pct"] < 0).sum()
)

print(
    "\nHumidity above 100:",
    (df["humidity_pct"] > 100).sum()
)


# ============================================================
# STEP 30 — DISPLAY DATE RANGE
# ============================================================

print("\n" + "=" * 70)
print("DATE RANGE")
print("=" * 70)

print(
    "First date:",
    df["date"].min()
)

print(
    "Last date:",
    df["date"].max()
)


# ============================================================
# STEP 31 — DISPLAY CLIMATE STATISTICS
# ============================================================

print("\n" + "=" * 70)
print("CLIMATE STATISTICS")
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
# STEP 32 — DISPLAY FIRST 10 ROWS
# ============================================================

print("\n" + "=" * 70)
print("FIRST 10 ROWS")
print("=" * 70)

print(
    df.head(10).to_string()
)


# ============================================================
# STEP 33 — SAVE CSV
# ============================================================

print("\n" + "=" * 70)
print("SAVING DATASET B")
print("=" * 70)

df.to_csv(
    OUTPUT_FILE,
    index=False
)

print(
    "\nDataset B saved successfully!"
)

print(
    "Output file:"
)

print(
    OUTPUT_FILE
)


# ============================================================
# STEP 34 — CLOSE DATASET
# ============================================================

ds.close()

print("\n" + "=" * 70)
print("PROCESSING COMPLETED")
print("=" * 70)