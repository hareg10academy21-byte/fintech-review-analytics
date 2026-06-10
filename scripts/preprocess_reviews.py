import pandas as pd

# load raw data
df = pd.read_csv(
    "data/raw/raw_reviews.csv"
)

print("Original Shape:", df.shape)

# count missing values
print("\nMissing Values:")
print(df.isnull().sum())

# remove duplicates
duplicates = df.duplicated().sum()
print("\nDuplicates:", duplicates)

df = df.drop_duplicates()

# remove missing review/rating
df = df.dropna(
    subset=["review", "rating"]
)

# normalize date
df["date"] = pd.to_datetime(
    df["date"]
).dt.strftime("%Y-%m-%d")

print("\nClean Shape:", df.shape)

# save cleaned dataset
df.to_csv(
    "data/raw/clean_reviews.csv",
    index=False
)

print("\nCleaned dataset saved.")