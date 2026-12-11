import numpy as np
import pandas as pd
import xarray as xr
from pathlib import Path


print("=" * 80)
print("PROCESSING AP HISTORICAL ERA5-LAND DATA")
print("CREATING DATASET B")
print("=" * 80)


# ============================================================================
# 1. PROJECT PATHS
# ============================================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]


INPUT_DIR = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "climate"
    / "raw"
    / "ap_historical"
)


OUTPUT_DIR = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "climate"
)


OUTPUT_FILE = (
    OUTPUT_DIR
    / "Dataset_B_AP_Historical_Climate.csv"
)


print()
print("Project root:")
print(PROJECT_ROOT)


print()
print("Input folder:")
print(INPUT_DIR)


print()
print("Output file:")
print(OUTPUT_FILE)


# ============================================================================
# 2. SETTINGS
# ============================================================================

START_DATE = pd.Timestamp(
    "2015-01-01"
)


END_DATE = pd.Timestamp(
    "2025-12-31"
)


EXPECTED_HOURS_PER_DAY = 24


# ---------------------------------------------------------------------------
# IMPORTANT
# ---------------------------------------------------------------------------
#
# Your current files contain only ONE geographic point.
#
# True  -> allows one-point testing.
#
# False -> stops the script if only one point is found.
#
# Keep True for your first test.
#
# Once you download multiple Andhra Pradesh locations,
# change this to False for the final Dataset B.
# ---------------------------------------------------------------------------

ALLOW_SINGLE_POINT_TEST = True


# ============================================================================
# 3. FUNCTION: FIND TIME COORDINATE
# ============================================================================

def get_time_coordinate(dataset):

    if "valid_time" in dataset.coords:

        return "valid_time"


    if "time" in dataset.coords:

        return "time"


    raise ValueError(
        "No valid_time or time coordinate found."
    )


# ============================================================================
# 4. FUNCTION: GET LATITUDE / LONGITUDE
# ============================================================================

def get_scalar_coordinate(
    dataset,
    coordinate_name
):

    if coordinate_name not in dataset.coords:

        raise ValueError(
            f"Coordinate '{coordinate_name}' "
            "was not found."
        )


    values = dataset[
        coordinate_name
    ].values


    if np.asarray(values).ndim != 0:

        raise ValueError(
            f"Coordinate '{coordinate_name}' "
            "is not scalar."
        )


    return float(values)


# ============================================================================
# 5. FUNCTION: UTC -> IST
# ============================================================================

def convert_time_to_ist(series):

    utc_time = pd.to_datetime(
        series,
        utc=True
    )


    ist_time = (
        utc_time
        .dt
        .tz_convert("Asia/Kolkata")
        .dt
        .tz_localize(None)
    )


    return ist_time


# ============================================================================
# 6. FUNCTION: REMOVE DUPLICATE TIME RECORDS
# ============================================================================

def deduplicate_time(
    dataframe,
    value_columns,
    location
):

    if dataframe.empty:

        return dataframe


    duplicate_mask = dataframe.duplicated(
        subset=["valid_time"],
        keep=False
    )


    if not duplicate_mask.any():

        return dataframe


    duplicate_rows = dataframe.loc[
        duplicate_mask
    ].sort_values(
        "valid_time"
    )


    grouped = duplicate_rows.groupby(
        "valid_time"
    )


    for timestamp, group in grouped:

        for column in value_columns:

            values = (
                group[column]
                .dropna()
                .to_numpy()
            )


            if len(values) > 1:

                if not np.allclose(
                    values,
                    values[0],
                    equal_nan=True
                ):

                    raise ValueError(
                        f"Conflicting duplicate values "
                        f"found at {location} "
                        f"for {timestamp} "
                        f"in {column}."
                    )


    print(
        f"      Duplicate timestamps found "
        f"for {location}."
    )


    print(
        "      Removing exact duplicates."
    )


    return (
        dataframe
        .sort_values("valid_time")
        .drop_duplicates(
            subset=["valid_time"],
            keep="first"
        )
        .reset_index(drop=True)
    )


# ============================================================================
# 7. FUNCTION: RELATIVE HUMIDITY
# ============================================================================

def calculate_relative_humidity(
    temperature_c,
    dewpoint_c
):

    # Saturation vapor pressure from air temperature.
    saturation_vapor_pressure = (
        6.112
        *
        np.exp(
            (
                17.67
                *
                temperature_c
            )
            /
            (
                temperature_c
                +
                243.5
            )
        )
    )


    # Actual vapor pressure from dewpoint.
    actual_vapor_pressure = (
        6.112
        *
        np.exp(
            (
                17.67
                *
                dewpoint_c
            )
            /
            (
                dewpoint_c
                +
                243.5
            )
        )
    )


    relative_humidity = (
        100.0
        *
        actual_vapor_pressure
        /
        saturation_vapor_pressure
    )


    return relative_humidity


# ============================================================================
# 8. FUNCTION: READ ONE NETCDF FILE
# ============================================================================

def read_netcdf_file(
    file_path
):

    print()
    print("-" * 80)

    print(
        "Reading:",
        file_path.name
    )


    dataset = xr.open_dataset(
        file_path
    )


    try:

        time_name = get_time_coordinate(
            dataset
        )


        latitude = get_scalar_coordinate(
            dataset,
            "latitude"
        )


        longitude = get_scalar_coordinate(
            dataset,
            "longitude"
        )


        location = (
            round(latitude, 6),
            round(longitude, 6)
        )


        variables = set(
            dataset.data_vars
        )


        print(
            "Location:",
            location
        )


        print(
            "Variables:",
            sorted(variables)
        )


        data = {
            "valid_time":
                dataset[
                    time_name
                ].values
        }


        if "t2m" in variables:

            data["t2m"] = dataset[
                "t2m"
            ].values


        if "d2m" in variables:

            data["d2m"] = dataset[
                "d2m"
            ].values


        if "tp" in variables:

            data["tp"] = dataset[
                "tp"
            ].values


        dataframe = pd.DataFrame(
            data
        )


        dataframe[
            "latitude"
        ] = latitude


        dataframe[
            "longitude"
        ] = longitude


        return (
            location,
            dataframe
        )


    finally:

        dataset.close()


# ============================================================================
# 9. CHECK INPUT FOLDER
# ============================================================================

if not INPUT_DIR.exists():

    print()
    print(
        "ERROR: Input folder does not exist."
    )

    raise SystemExit(1)


# ============================================================================
# 10. FIND NETCDF FILES
# ============================================================================

files = sorted(
    INPUT_DIR.glob("*.nc")
)


if not files:

    print()
    print(
        "ERROR: No NetCDF files found."
    )

    raise SystemExit(1)


print()
print("=" * 80)
print("INPUT FILES")
print("=" * 80)


for file_path in files:

    size_mb = (
        file_path.stat().st_size
        /
        (1024 * 1024)
    )


    print(
        f"{file_path.name} "
        f"-> {size_mb:.2f} MB"
    )


# ============================================================================
# 11. CREATE STORAGE FOR DATA
# ============================================================================

temperature_parts = {}

precipitation_parts = {}


# ============================================================================
# 12. READ ALL NETCDF FILES
# ============================================================================

for file_path in files:

    result = read_netcdf_file(
        file_path
    )


    location, dataframe = result


    # ------------------------------------------------------------------------
    # Temperature + Dewpoint
    # ------------------------------------------------------------------------

    if (
        "t2m" in dataframe.columns
        and
        "d2m" in dataframe.columns
    ):

        temperature_parts.setdefault(
            location,
            []
        ).append(
            dataframe[
                [
                    "valid_time",
                    "latitude",
                    "longitude",
                    "t2m",
                    "d2m"
                ]
            ]
        )


    # ------------------------------------------------------------------------
    # Precipitation
    # ------------------------------------------------------------------------

    if "tp" in dataframe.columns:

        precipitation_parts.setdefault(
            location,
            []
        ).append(
            dataframe[
                [
                    "valid_time",
                    "latitude",
                    "longitude",
                    "tp"
                ]
            ]
        )


# ============================================================================
# 13. FIND ALL LOCATIONS
# ============================================================================

temperature_locations = set(
    temperature_parts.keys()
)


precipitation_locations = set(
    precipitation_parts.keys()
)


all_locations = (
    temperature_locations
    |
    precipitation_locations
)


print()
print("=" * 80)
print("LOCATION SUMMARY")
print("=" * 80)


print()
print(
    "Temperature/dewpoint locations:",
    len(temperature_locations)
)


print(
    "Precipitation locations:",
    len(precipitation_locations)
)


print(
    "Total unique locations:",
    len(all_locations)
)


for location in sorted(
    all_locations
):

    print(
        f"Latitude={location[0]}, "
        f"Longitude={location[1]}"
    )


# ============================================================================
# 14. CHECK LOCATION COUNT
# ============================================================================

if len(all_locations) == 0:

    print()
    print(
        "ERROR: No usable locations found."
    )

    raise SystemExit(1)


if len(all_locations) == 1:

    print()
    print(
        "WARNING: Only ONE geographic point "
        "was found."
    )


    print(
        "This run will create a one-point "
        "Dataset B test."
    )


    print(
        "It is NOT yet the final AP-wide dataset."
    )


    if not ALLOW_SINGLE_POINT_TEST:

        print()
        print(
            "Stopping because "
            "ALLOW_SINGLE_POINT_TEST=False."
        )

        raise SystemExit(1)


# ============================================================================
# 15. PROCESS EACH LOCATION
# ============================================================================

all_daily_frames = []


for location in sorted(
    all_locations
):

    latitude, longitude = location


    print()
    print("=" * 80)

    print(
        "PROCESSING LOCATION"
    )

    print(
        "Latitude:",
        latitude
    )

    print(
        "Longitude:",
        longitude
    )

    print("=" * 80)


    # ========================================================================
    # Temperature data must exist
    # ========================================================================

    if location not in temperature_parts:

        print(
            "ERROR: Temperature/dewpoint "
            "data missing."
        )

        continue


    # ========================================================================
    # Precipitation data must exist
    # ========================================================================

    if location not in precipitation_parts:

        print(
            "ERROR: Precipitation "
            "data missing."
        )

        continue


    # ========================================================================
    # Combine temperature files
    # ========================================================================

    temperature_df = pd.concat(
        temperature_parts[location],
        ignore_index=True
    )


    temperature_df[
        "valid_time"
    ] = pd.to_datetime(
        temperature_df[
            "valid_time"
        ],
        utc=True
    )


    temperature_df = deduplicate_time(
        temperature_df,
        [
            "t2m",
            "d2m"
        ],
        location
    )


    # ========================================================================
    # Combine precipitation files
    # ========================================================================

    precipitation_df = pd.concat(
        precipitation_parts[location],
        ignore_index=True
    )


    precipitation_df[
        "valid_time"
    ] = pd.to_datetime(
        precipitation_df[
            "valid_time"
        ],
        utc=True
    )


    precipitation_df = deduplicate_time(
        precipitation_df,
        [
            "tp"
        ],
        location
    )


    # ========================================================================
    # UTC -> IST
    # ========================================================================

    temperature_df[
        "valid_time"
    ] = convert_time_to_ist(
        temperature_df[
            "valid_time"
        ]
    )


    precipitation_df[
        "valid_time"
    ] = convert_time_to_ist(
        precipitation_df[
            "valid_time"
        ]
    )


    # ========================================================================
    # Filter 2015-2025
    # ========================================================================

    temperature_df = temperature_df[
        (
            temperature_df[
                "valid_time"
            ]
            >= START_DATE
        )
        &
        (
            temperature_df[
                "valid_time"
            ]
            <
            END_DATE
            +
            pd.Timedelta(days=1)
        )
    ].copy()


    precipitation_df = precipitation_df[
        (
            precipitation_df[
                "valid_time"
            ]
            >= START_DATE
        )
        &
        (
            precipitation_df[
                "valid_time"
            ]
            <
            END_DATE
            +
            pd.Timedelta(days=1)
        )
    ].copy()


    # ========================================================================
    # Kelvin -> Celsius
    # ========================================================================

    temperature_df[
        "t2m_c"
    ] = (
        temperature_df[
            "t2m"
        ]
        -
        273.15
    )


    temperature_df[
        "d2m_c"
    ] = (
        temperature_df[
            "d2m"
        ]
        -
        273.15
    )


    # ========================================================================
    # Calculate Relative Humidity
    # ========================================================================

    temperature_df[
        "humidity_pct"
    ] = calculate_relative_humidity(
        temperature_df[
            "t2m_c"
        ],
        temperature_df[
            "d2m_c"
        ]
    )


    # ========================================================================
    # Check abnormal humidity
    # ========================================================================

    invalid_humidity = (
        (
            temperature_df[
                "humidity_pct"
            ]
            <
            0
        )
        |
        (
            temperature_df[
                "humidity_pct"
            ]
            >
            100
        )
    ).sum()


    if invalid_humidity > 0:

        print(
            f"Warning: {invalid_humidity} "
            "hourly humidity values are "
            "outside 0-100%."
        )


        print(
            "Clipping them to the "
            "physical 0-100% range."
        )


    temperature_df[
        "humidity_pct"
    ] = (
        temperature_df[
            "humidity_pct"
        ]
        .clip(
            lower=0,
            upper=100
        )
    )


    # ========================================================================
    # Precipitation: metres -> millimetres
    # ========================================================================

    precipitation_df[
        "rainfall_mm"
    ] = (
        precipitation_df[
            "tp"
        ]
        *
        1000.0
    )


    # ========================================================================
    # Negative rainfall check
    # ========================================================================

    negative_rainfall = (
        precipitation_df[
            "rainfall_mm"
        ]
        <
        0
    ).sum()


    if negative_rainfall > 0:

        raise ValueError(
            "Negative precipitation found."
        )


    # ========================================================================
    # Select columns
    # ========================================================================

    temperature_df = temperature_df[
        [
            "valid_time",
            "latitude",
            "longitude",
            "t2m_c",
            "d2m_c",
            "humidity_pct"
        ]
    ]


    precipitation_df = precipitation_df[
        [
            "valid_time",
            "latitude",
            "longitude",
            "rainfall_mm"
        ]
    ]


    # ========================================================================
    # Merge temperature + precipitation
    # ========================================================================

    hourly = pd.merge(
        temperature_df,
        precipitation_df,
        on=[
            "valid_time",
            "latitude",
            "longitude"
        ],
        how="inner",
        validate="one_to_one"
    )


    hourly = hourly.sort_values(
        "valid_time"
    )


    print()
    print(
        "Matched hourly records:",
        len(hourly)
    )


    if hourly.empty:

        print(
            "No matching hourly records."
        )

        continue


    # ========================================================================
    # Create local calendar date
    # ========================================================================

    hourly[
        "date"
    ] = (
        hourly[
            "valid_time"
        ]
        .dt
        .floor("D")
    )


    # ========================================================================
    # Hourly -> Daily
    # ========================================================================

    daily = (
        hourly
        .groupby(
            [
                "date",
                "latitude",
                "longitude"
            ],
            as_index=False
        )
        .agg(
            min_temp_c=(
                "t2m_c",
                "min"
            ),

            max_temp_c=(
                "t2m_c",
                "max"
            ),

            mean_temp_c=(
                "t2m_c",
                "mean"
            ),

            rainfall_mm=(
                "rainfall_mm",
                "sum"
            ),

            humidity_pct=(
                "humidity_pct",
                "mean"
            ),

            hourly_records=(
                "valid_time",
                "count"
            )
        )
    )


    # ========================================================================
    # Temperature validation
    # ========================================================================

    invalid_temperature = (
        (
            daily[
                "min_temp_c"
            ]
            >
            daily[
                "mean_temp_c"
            ]
        )
        |
        (
            daily[
                "mean_temp_c"
            ]
            >
            daily[
                "max_temp_c"
            ]
        )
    )


    if invalid_temperature.any():

        raise ValueError(
            "Temperature relationship "
            "validation failed."
        )


    # ========================================================================
    # Check complete days
    # ========================================================================

    incomplete_days = (
        daily[
            "hourly_records"
        ]
        !=
        EXPECTED_HOURS_PER_DAY
    )


    incomplete_count = int(
        incomplete_days.sum()
    )


    if incomplete_count > 0:

        print()
        print(
            f"Warning: {incomplete_count} "
            "incomplete days found."
        )


        print(
            "Incomplete days will be removed "
            "from Dataset B."
        )


        daily = daily[
            ~incomplete_days
        ].copy()


    # ========================================================================
    # Keep final columns
    # ========================================================================

    daily = daily[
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


    all_daily_frames.append(
        daily
    )


    print(
        "Valid daily records:",
        len(daily)
    )


# ============================================================================
# 16. CHECK FINAL DATA
# ============================================================================

if not all_daily_frames:

    print()
    print(
        "ERROR: No daily climate data "
        "was successfully produced."
    )

    raise SystemExit(1)


# ============================================================================
# 17. COMBINE ALL LOCATIONS
# ============================================================================

dataset_b = pd.concat(
    all_daily_frames,
    ignore_index=True
)


# ============================================================================
# 18. SORT
# ============================================================================

dataset_b = dataset_b.sort_values(
    [
        "date",
        "latitude",
        "longitude"
    ]
).reset_index(
    drop=True
)


# ============================================================================
# 19. FINAL DATE FILTER
# ============================================================================

dataset_b = dataset_b[
    (
        dataset_b[
            "date"
        ]
        >= START_DATE
    )
    &
    (
        dataset_b[
            "date"
        ]
        <= END_DATE
    )
].copy()


# ============================================================================
# 20. REQUIRED COLUMNS
# ============================================================================

required_columns = [
    "date",
    "latitude",
    "longitude",
    "rainfall_mm",
    "min_temp_c",
    "max_temp_c",
    "mean_temp_c",
    "humidity_pct"
]


missing_columns = [
    column
    for column in required_columns
    if column not in dataset_b.columns
]


if missing_columns:

    raise ValueError(
        f"Missing columns: "
        f"{missing_columns}"
    )


# ============================================================================
# 21. MISSING VALUE CHECK
# ============================================================================

missing_values = dataset_b[
    required_columns
].isna().sum()


print()
print("=" * 80)
print("MISSING VALUE CHECK")
print("=" * 80)

print(
    missing_values
)


if missing_values.sum() > 0:

    raise ValueError(
        "Missing values remain in "
        "required Dataset B columns."
    )


# ============================================================================
# 22. RAINFALL VALIDATION
# ============================================================================

if (
    dataset_b[
        "rainfall_mm"
    ]
    <
    0
).any():

    raise ValueError(
        "Negative rainfall found."
    )


# ============================================================================
# 23. HUMIDITY VALIDATION
# ============================================================================

if (
    (
        dataset_b[
            "humidity_pct"
        ]
        <
        0
    )
    |
    (
        dataset_b[
            "humidity_pct"
        ]
        >
        100
    )
).any():

    raise ValueError(
        "Humidity outside 0-100% found."
    )


# ============================================================================
# 24. TEMPERATURE VALIDATION
# ============================================================================

if (
    dataset_b[
        "min_temp_c"
    ]
    >
    dataset_b[
        "max_temp_c"
    ]
).any():

    raise ValueError(
        "Minimum temperature "
        "greater than maximum temperature."
    )


# ============================================================================
# 25. DUPLICATE VALIDATION
# ============================================================================

duplicate_mask = dataset_b.duplicated(
    subset=[
        "date",
        "latitude",
        "longitude"
    ],
    keep=False
)


duplicate_count = int(
    duplicate_mask.sum()
)


print()
print("=" * 80)
print("DUPLICATE CHECK")
print("=" * 80)


print(
    "Duplicate rows:",
    duplicate_count
)


if duplicate_count > 0:

    raise ValueError(
        "Duplicate date/latitude/longitude "
        "records found."
    )


# ============================================================================
# 26. FINAL DATASET INFORMATION
# ============================================================================

unique_locations = (
    dataset_b[
        [
            "latitude",
            "longitude"
        ]
    ]
    .drop_duplicates()
)


print()
print("=" * 80)
print("FINAL DATASET B INFORMATION")
print("=" * 80)


print()
print(
    "Number of rows:",
    len(dataset_b)
)


print()
print(
    "Number of unique locations:",
    len(unique_locations)
)


print()
print("Date range:")

print(
    dataset_b[
        "date"
    ].min()
)

print(
    dataset_b[
        "date"
    ].max()
)


print()
print("Columns:")

for column in dataset_b.columns:

    print(
        " -",
        column
    )


# ============================================================================
# 27. DESCRIPTIVE STATISTICS
# ============================================================================

print()
print("=" * 80)
print("DESCRIPTIVE STATISTICS")
print("=" * 80)


print(
    dataset_b[
        [
            "rainfall_mm",
            "min_temp_c",
            "max_temp_c",
            "mean_temp_c",
            "humidity_pct"
        ]
    ].describe()
)


# ============================================================================
# 28. CREATE OUTPUT FOLDER
# ============================================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================================
# 29. SAVE DATASET B
# ============================================================================

dataset_b.to_csv(
    OUTPUT_FILE,
    index=False
)


# ============================================================================
# 30. FINAL RESULT
# ============================================================================

print()
print("=" * 80)
print("DATASET B CREATED SUCCESSFULLY")
print("=" * 80)


print()
print("Saved to:")

print(
    OUTPUT_FILE
)


print()
print(
    "Final rows:",
    len(dataset_b)
)


print(
    "Final locations:",
    len(unique_locations)
)


# ============================================================================
# 31. IMPORTANT FINAL MESSAGE
# ============================================================================

if len(unique_locations) == 1:

    print()
    print("=" * 80)
    print("IMPORTANT")
    print("=" * 80)

    print(
        "This is currently a ONE-POINT "
        "Dataset B test output."
    )

    print(
        "It is NOT the final AP-wide Dataset B."
    )

    print(
        "You need multiple Andhra Pradesh "
        "locations before calling it AP-wide."
    )


else:

    print()
    print("=" * 80)
    print("AP MULTI-LOCATION DATASET B CREATED")
    print("=" * 80)

    print(
        "Multiple geographic locations "
        "are present."
    )

    print(
        "The Dataset B CSV contains "
        "historical climate information "
        "for those locations."
    )


print()
print("=" * 80)