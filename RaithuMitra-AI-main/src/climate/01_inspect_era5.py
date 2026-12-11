import xarray as xr

# Path to the raw ERA5-Land file
file_path = r"D:\Projects\CropRecommendationSystem\data\raw\climate\raw\data_0.nc"

# Open NetCDF file
ds = xr.open_dataset(file_path)

print("\n========== DATASET INFORMATION ==========\n")

print(ds)

print("\n========== DIMENSIONS ==========\n")
print(ds.dims)

print("\n========== COORDINATES ==========\n")
print(ds.coords)

print("\n========== VARIABLES ==========\n")
print(ds.data_vars)

print("\n========== VARIABLE NAMES ==========\n")
for variable in ds.data_vars:
    print(variable)

print("\n========== ATTRIBUTES ==========\n")
print(ds.attrs)