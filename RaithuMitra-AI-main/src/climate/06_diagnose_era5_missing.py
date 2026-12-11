import xarray as xr

file_path = r"D:\Projects\CropRecommendationSystem\data\raw\climate\raw\data_0.nc"

print("=" * 70)
print("OPENING ERA5-LAND FILE")
print("=" * 70)

ds = xr.open_dataset(file_path)

print(ds)

print("\n" + "=" * 70)
print("DIMENSIONS")
print("=" * 70)

for name, size in ds.sizes.items():
    print(name, "=", size)

print("\n" + "=" * 70)
print("TEMPERATURE VALID VALUES")
print("=" * 70)

t2m = ds["t2m"]

print("Total values:", t2m.size)
print("Missing values:", int(t2m.isnull().sum()))
print(
    "Valid values:",
    int(t2m.notnull().sum())
)

print("\n" + "=" * 70)
print("DEWPOINT VALID VALUES")
print("=" * 70)

d2m = ds["d2m"]

print("Total values:", d2m.size)
print("Missing values:", int(d2m.isnull().sum()))
print(
    "Valid values:",
    int(d2m.notnull().sum())
)

print("\n" + "=" * 70)
print("PRECIPITATION VALID VALUES")
print("=" * 70)

tp = ds["tp"]

print("Total values:", tp.size)
print("Missing values:", int(tp.isnull().sum()))
print(
    "Valid values:",
    int(tp.notnull().sum())
)

print("\n" + "=" * 70)
print("COORDINATES")
print("=" * 70)

for coord in ds.coords:
    print(
        coord,
        "shape =",
        ds[coord].shape
    )

print("\n" + "=" * 70)
print("EXPERIMENT VERSION")
print("=" * 70)

if "expver" in ds.coords:
    print(ds["expver"].values)

print("\n" + "=" * 70)
print("NUMBER")
print("=" * 70)

if "number" in ds.coords:
    print(ds["number"].values)

ds.close()

print("\nDiagnosis completed.")