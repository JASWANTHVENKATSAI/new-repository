import xarray as xr
from pathlib import Path


print("=" * 80)
print("AP HISTORICAL ERA5-LAND FILE INSPECTION")
print("=" * 80)


# ============================================================================
# 1. PROJECT PATH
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


print()
print("Project root:")
print(PROJECT_ROOT)

print()
print("Input folder:")
print(INPUT_DIR)


# ============================================================================
# 2. CHECK INPUT FOLDER
# ============================================================================

if not INPUT_DIR.exists():

    print()
    print("ERROR: AP historical folder does not exist.")

    raise SystemExit(1)


# ============================================================================
# 3. FIND NETCDF FILES
# ============================================================================

files = sorted(INPUT_DIR.glob("*.nc"))


if not files:

    print()
    print("ERROR: No .nc files found.")

    raise SystemExit(1)


print()
print("=" * 80)
print("NETCDF FILES FOUND")
print("=" * 80)

print()
print("Number of files:", len(files))


for index, file_path in enumerate(files, start=1):

    size_mb = file_path.stat().st_size / (1024 * 1024)

    print(
        f"{index}. {file_path.name} "
        f"| Size: {size_mb:.2f} MB"
    )


# ============================================================================
# 4. VARIABLES / LOCATIONS / DATE RANGE
# ============================================================================

all_variables = set()

all_locations = set()

location_records = []

global_start = None

global_end = None


# ============================================================================
# 5. INSPECT EVERY FILE
# ============================================================================

for file_path in files:

    print()
    print("=" * 80)
    print("FILE")
    print("=" * 80)

    print()
    print(file_path.name)

    print()
    print("-" * 80)
    print("OPENING DATASET")
    print("-" * 80)


    try:

        ds = xr.open_dataset(file_path)


        # ====================================================================
        # DATASET STRUCTURE
        # ====================================================================

        print()
        print("-" * 80)
        print("DATASET STRUCTURE")
        print("-" * 80)

        print(ds)


        # ====================================================================
        # VARIABLES
        # ====================================================================

        variables = list(ds.data_vars)

        all_variables.update(variables)


        print()
        print("-" * 80)
        print("DATA VARIABLES")
        print("-" * 80)

        print(variables)


        # ====================================================================
        # COORDINATES
        # ====================================================================

        coordinates = list(ds.coords)


        print()
        print("-" * 80)
        print("COORDINATES")
        print("-" * 80)

        print(coordinates)


        # ====================================================================
        # DIMENSIONS
        # ====================================================================

        print()
        print("-" * 80)
        print("DIMENSIONS")
        print("-" * 80)

        print(dict(ds.sizes))


        # ====================================================================
        # TIME
        # ====================================================================

        if "valid_time" in ds.coords:

            time_name = "valid_time"

        elif "time" in ds.coords:

            time_name = "time"

        else:

            print()
            print("ERROR: No time coordinate found.")

            ds.close()

            continue


        time_values = ds[time_name].values


        print()
        print("-" * 80)
        print("TIME INFORMATION")
        print("-" * 80)

        print()
        print("Time coordinate:")
        print(time_name)

        print()
        print("Number of records:")
        print(len(time_values))


        if len(time_values) > 0:

            file_start = time_values[0]

            file_end = time_values[-1]


            print()
            print("First time:")
            print(file_start)


            print()
            print("Last time:")
            print(file_end)


            if global_start is None:

                global_start = file_start

            elif file_start < global_start:

                global_start = file_start


            if global_end is None:

                global_end = file_end

            elif file_end > global_end:

                global_end = file_end


        # ====================================================================
        # LATITUDE
        # ====================================================================

        print()
        print("-" * 80)
        print("LATITUDE")
        print("-" * 80)


        if "latitude" in ds.coords:

            latitude_values = ds["latitude"].values

            print()
            print("Shape:")
            print(latitude_values.shape)

            print()
            print("Values:")
            print(latitude_values)


        else:

            print("Latitude coordinate not found.")


        # ====================================================================
        # LONGITUDE
        # ====================================================================

        print()
        print("-" * 80)
        print("LONGITUDE")
        print("-" * 80)


        if "longitude" in ds.coords:

            longitude_values = ds["longitude"].values

            print()
            print("Shape:")
            print(longitude_values.shape)

            print()
            print("Values:")
            print(longitude_values)


        else:

            print("Longitude coordinate not found.")


        # ====================================================================
        # LOCATION
        # ====================================================================

        if (
            "latitude" in ds.coords
            and
            "longitude" in ds.coords
        ):

            latitude_values = ds["latitude"].values

            longitude_values = ds["longitude"].values


            # This project currently uses ERA5-Land time-series
            # point files. Therefore latitude and longitude should
            # each contain one scalar value.

            if (
                latitude_values.ndim == 0
                and
                longitude_values.ndim == 0
            ):

                latitude = round(
                    float(latitude_values),
                    6
                )

                longitude = round(
                    float(longitude_values),
                    6
                )


                location = (
                    latitude,
                    longitude
                )


                all_locations.add(location)


                location_records.append(
                    (
                        file_path.name,
                        latitude,
                        longitude
                    )
                )


        # ====================================================================
        # VARIABLE DETAILS
        # ====================================================================

        print()
        print("-" * 80)
        print("VARIABLE DETAILS")
        print("-" * 80)


        for variable_name in variables:

            variable = ds[variable_name]


            print()
            print("-" * 80)

            print("Variable:", variable_name)

            print(
                "Dimensions:",
                variable.dims
            )

            print(
                "Shape:",
                variable.shape
            )

            print(
                "Data type:",
                variable.dtype
            )

            print(
                "Units:",
                variable.attrs.get(
                    "units",
                    "Not specified"
                )
            )

            print(
                "Long name:",
                variable.attrs.get(
                    "long_name",
                    "Not specified"
                )
            )


        # ====================================================================
        # REQUIRED VARIABLES
        # ====================================================================

        print()
        print("-" * 80)
        print("REQUIRED VARIABLE CHECK")
        print("-" * 80)


        required_variables = [
            "t2m",
            "d2m",
            "tp"
        ]


        for required_variable in required_variables:

            if required_variable in variables:

                print(
                    f"{required_variable} -> FOUND"
                )

            else:

                print(
                    f"{required_variable} -> NOT FOUND"
                )


        ds.close()


    except Exception as error:

        print()
        print(
            "ERROR while reading:",
            file_path.name
        )

        print(
            "Reason:",
            error
        )


# ============================================================================
# 6. OVERALL SUMMARY
# ============================================================================

print()
print("=" * 80)
print("OVERALL SUMMARY")
print("=" * 80)


print()
print("Total NetCDF files:")
print(len(files))


print()
print("All variables found:")
print(sorted(all_variables))


print()
print("Overall first time:")
print(global_start)


print()
print("Overall last time:")
print(global_end)


print()
print("Unique geographic locations:")
print(len(all_locations))


# ============================================================================
# 7. PRINT LOCATIONS
# ============================================================================

if all_locations:

    print()
    print("Locations:")

    for latitude, longitude in sorted(all_locations):

        print(
            f"Latitude: {latitude}, "
            f"Longitude: {longitude}"
        )


# ============================================================================
# 8. FILE -> LOCATION
# ============================================================================

print()
print("File -> Location mapping:")


for (
    file_name,
    latitude,
    longitude
) in location_records:

    print(
        f"{file_name} -> "
        f"latitude={latitude}, "
        f"longitude={longitude}"
    )


# ============================================================================
# 9. FINAL MESSAGE
# ============================================================================

print()
print("=" * 80)
print("AP HISTORICAL INSPECTION COMPLETED")
print("=" * 80)


if len(all_locations) == 1:

    print()
    print("WARNING:")
    print(
        "Only ONE geographic point was found."
    )

    print(
        "These files can be used to test the "
        "Dataset-B processing pipeline."
    )

    print(
        "They are NOT yet an AP-wide climate dataset."
    )


elif len(all_locations) > 1:

    print()
    print(
        "Multiple geographic points were found."
    )

    print(
        "The files can be processed into "
        "a multi-location Dataset B."
    )