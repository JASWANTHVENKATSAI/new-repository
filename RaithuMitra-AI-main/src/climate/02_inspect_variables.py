import xarray as xr

file_path = r"D:\Projects\CropRecommendationSystem\data\raw\climate\raw\data_0.nc"

ds = xr.open_dataset(file_path)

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