import pandas as pd

file_path = r"D:\Projects\CropRecommendationSystem\data\raw\climate\processed\Dataset_B_AP_Historical_Climate_2020.csv"

print("=" * 70)
print("LOADING DATASET B")
print("=" * 70)

df = pd.read_csv(file_path)

print("Dataset loaded successfully.")

print("\n" + "=" * 70)
print("SHAPE")
print("=" * 70)

print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\n" + "=" * 70)
print("COLUMNS")
print("=" * 70)

for column in df.columns:
    print("-", column)

print("\n" + "=" * 70)
print("DATE INFORMATION")
print("=" * 70)

df["date"] = pd.to_datetime(df["date"])

print("First date:", df["date"].min())
print("Last date:", df["date"].max())

print("Number of unique dates:", df["date"].nunique())

print("\n" + "=" * 70)
print("LOCATION INFORMATION")
print("=" * 70)

print("Latitude minimum:", df["latitude"].min())
print("Latitude maximum:", df["latitude"].max())

print("Longitude minimum:", df["longitude"].min())
print("Longitude maximum:", df["longitude"].max())

print("Unique latitudes:", df["latitude"].nunique())
print("Unique longitudes:", df["longitude"].nunique())

print("\n" + "=" * 70)
print("MISSING VALUES")
print("=" * 70)

print(df.isna().sum())

print("\n" + "=" * 70)
print("DUPLICATES")
print("=" * 70)

print("Duplicate rows:", df.duplicated().sum())

print("\n" + "=" * 70)
print("STATISTICS")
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

print("\n" + "=" * 70)
print("VALIDATION COMPLETED")
print("=" * 70)