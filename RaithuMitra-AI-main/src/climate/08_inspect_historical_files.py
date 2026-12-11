import xarray as xr
from pathlib import Path


print("=" * 80)
print("HISTORICAL ERA5-LAND FILE INSPECTION")
print("=" * 80)


# ============================================================
# 1. PROJECT PATH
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


print()
print("Project root:")
print(PROJECT_ROOT)

print()
print("Historical folder:")
print(HISTORICAL_FOLDER)


# ============================================================
# 2. CHECK HISTORICAL FOLDER
# ============================================================

if not HISTORICAL_FOLDER.exists():

    print()
    print("ERROR: Historical folder does not exist.")
    print("Create:")
    print(HISTORICAL_FOLDER)

    raise SystemExit


# ============================================================
# 3. FIND NETCDF FILES
# ============================================================

nc_files = sorted(HISTORICAL_FOLDER.glob("*.nc"))


print()
print("=" * 80)
print("NETCDF FILES FOUND")
print("=" * 80)

if len(nc_files) == 0:

    print()
    print("ERROR: No .nc files found.")

    raise SystemExit


for index, file_path in enumerate(nc_files, start=1):

    print()
    print(f"{index}. {file_path.name}")
    print(f"   Size: {file_path.stat().st_size / (1024 * 1024):.2f} MB")


# ============================================================
# 4. INSPECT EACH FILE
# ============================================================

for file_path in nc_files:

    print()
    print()
    print("=" * 80)
    print("FILE")
    print("=" * 80)

    print(file_path.name)

    print()
    print("-" * 80)
    print("OPENING DATASET")
    print("-" * 80)

    try:

        ds = xr.open_dataset(file_path)

    except Exception as e:

        print()
        print("ERROR OPENING FILE:")
        print(e)

        continue


    # ========================================================
    # DATASET STRUCTURE
    # ========================================================

    print()
    print("-" * 80)
    print("DATASET STRUCTURE")
    print("-" * 80)

    print(ds)


    # ========================================================
    # VARIABLES
    # ========================================================

    print()
    print("-" * 80)
    print("DATA VARIABLES")
    print("-" * 80)

    print(list(ds.data_vars))


    # ========================================================
    # COORDINATES
    # ========================================================

    print()
    print("-" * 80)
    print("COORDINATES")
    print("-" * 80)

    print(list(ds.coords))


    # ========================================================
    # DIMENSIONS
    # ========================================================

    print()
    print("-" * 80)
    print("DIMENSIONS")
    print("-" * 80)

    print(ds.dims)


    # ========================================================
    # VARIABLE DETAILS
    # ========================================================

    print()
    print("-" * 80)
    print("VARIABLE DETAILS")
    print("-" * 80)

    for variable_name in ds.data_vars:

        variable = ds[variable_name]

        print()
        print("Variable:", variable_name)
        print("Dimensions:", variable.dims)
        print("Shape:", variable.shape)
        print("Data type:", variable.dtype)

        print(
            "Units:",
            variable.attrs.get("units", "Not specified")
        )

        print(
            "Long name:",
            variable.attrs.get("long_name", "Not specified")
        )


    # ========================================================
    # TIME COORDINATE
    # ========================================================

    print()
    print("-" * 80)
    print("TIME INFORMATION")
    print("-" * 80)

    time_name = None

    if "valid_time" in ds.coords:

        time_name = "valid_time"

    elif "time" in ds.coords:

        time_name = "time"

    elif "date" in ds.coords:

        time_name = "date"


    if time_name is not None:

        time_values = ds[time_name]

        print()
        print("Time coordinate:")
        print(time_name)

        print()
        print("Number of records:")
        print(len(time_values))

        print()
        print("First time:")
        print(time_values.values[0])

        print()
        print("Last time:")
        print(time_values.values[-1])

    else:

        print("No standard time coordinate found.")


    # ========================================================
    # LATITUDE
    # ========================================================

    print()
    print("-" * 80)
    print("LATITUDE")
    print("-" * 80)

    if "latitude" in ds.coords:

        latitude = ds["latitude"]

        print("Latitude values:")
        print(latitude.values)

        print("Latitude count:")
        print(latitude.size)

    else:

        print("Latitude not found.")


    # ========================================================
    # LONGITUDE
    # ========================================================

    print()
    print("-" * 80)
    print("LONGITUDE")
    print("-" * 80)

    if "longitude" in ds.coords:

        longitude = ds["longitude"]

        print("Longitude values:")
        print(longitude.values)

        print("Longitude count:")
        print(longitude.size)

    else:

        print("Longitude not found.")


    # ========================================================
    # REQUIRED VARIABLE CHECK
    # ========================================================

    print()
    print("-" * 80)
    print("REQUIRED VARIABLE CHECK")
    print("-" * 80)

    required_variables = [
        "t2m",
        "d2m",
        "tp"
    ]

    for required in required_variables:

        if required in ds.data_vars:

            print(required, "-> FOUND")

        else:

            print(required, "-> NOT FOUND")


    # ========================================================
    # CLOSE DATASET
    # ========================================================

    ds.close()


# ============================================================
# FINISHED
# ============================================================

print()
print()
print("=" * 80)
print("HISTORICAL FILE INSPECTION COMPLETED")
print("=" * 80)