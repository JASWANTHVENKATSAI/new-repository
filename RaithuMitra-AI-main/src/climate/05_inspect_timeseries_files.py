import xarray as xr
import os


# ============================================================
# FILE 1 — TEMPERATURE FILE
# ============================================================

temperature_file = r"D:\Projects\CropRecommendationSystem\data\raw\climate\raw\reanalysis-era5-land-timeseries-sfc-2m-temperature89d0uynw.nc"


# ============================================================
# FILE 2 — PRECIPITATION FILE
# ============================================================

precipitation_file = r"D:\Projects\CropRecommendationSystem\data\raw\climate\raw\reanalysis-era5-land-timeseries-sfc-pressure-precipitationkgvrsxbe.nc"


# ============================================================
# FUNCTION TO INSPECT A NETCDF FILE
# ============================================================

def inspect_file(file_path):

    print("\n")
    print("=" * 80)
    print("FILE")
    print("=" * 80)

    print(file_path)

    print("\nFile exists:", os.path.exists(file_path))

    if not os.path.exists(file_path):
        print("ERROR: File not found.")
        return

    print("\nOpening file...")

    ds = xr.open_dataset(file_path)

    print("\nDataset:")
    print(ds)

    print("\n" + "=" * 80)
    print("DIMENSIONS")
    print("=" * 80)

    for name, size in ds.sizes.items():
        print(name, "=", size)

    print("\n" + "=" * 80)
    print("COORDINATES")
    print("=" * 80)

    for coord_name in ds.coords:

        coord = ds[coord_name]

        print("\nCoordinate:", coord_name)
        print("Shape:", coord.shape)

        if coord.size > 0:

            print(
                "First:",
                coord.values.flat[0]
            )

            print(
                "Last:",
                coord.values.flat[-1]
            )

    print("\n" + "=" * 80)
    print("DATA VARIABLES")
    print("=" * 80)

    for variable_name in ds.data_vars:

        variable = ds[variable_name]

        print("\nVariable:", variable_name)

        print(
            "Dimensions:",
            variable.dims
        )

        print(
            "Shape:",
            variable.shape
        )

        print(
            "Units:",
            variable.attrs.get("units")
        )

        print(
            "Long name:",
            variable.attrs.get("long_name")
        )

        print(
            "Standard name:",
            variable.attrs.get("standard_name")
        )

        print("-" * 70)

    ds.close()

    print("\nInspection completed.")


# ============================================================
# INSPECT FILE 1
# ============================================================

print("\n")
print("#" * 80)
print("# FILE 1 — TEMPERATURE")
print("#" * 80)

inspect_file(temperature_file)


# ============================================================
# INSPECT FILE 2
# ============================================================

print("\n")
print("#" * 80)
print("# FILE 2 — PRECIPITATION")
print("#" * 80)

inspect_file(precipitation_file)


print("\n")
print("=" * 80)
print("BOTH FILES INSPECTED")
print("=" * 80)