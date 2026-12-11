import xarray as xr

file_path = r"D:\Projects\CropRecommendationSystem\data\raw\climate\raw\data_0.nc"

print("Opening ERA5-Land file...")

ds = xr.open_dataset(file_path)

print("\n========== DATASET ==========\n")
print(ds)

print("\n========== DIMENSIONS ==========\n")
for name, size in ds.sizes.items():
    print(name, "=", size)

print("\n========== COORDINATES ==========\n")

for coord_name in ds.coords:
    coord = ds[coord_name]

    print("Coordinate:", coord_name)
    print("Shape:", coord.shape)

    if coord.size > 0:
        print("First:", coord.values.flat[0])
        print("Last:", coord.values.flat[-1])

    print("-" * 60)

print("\n========== VARIABLES ==========\n")

for variable_name in ds.data_vars:

    variable = ds[variable_name]

    print("Variable:", variable_name)
    print("Dimensions:", variable.dims)
    print("Shape:", variable.shape)
    print("Units:", variable.attrs.get("units"))
    print("Long name:", variable.attrs.get("long_name"))
    print("-" * 60)

ds.close()

print("\nInspection completed.")