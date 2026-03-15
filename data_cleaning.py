import pandas as pd

# Load dataset
df = pd.read_csv("dirty_data.csv")

print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing Age with mean
df["Age"].fillna(df["Age"].mean(), inplace=True)

# Fill missing City with Unknown
df["City"].fillna("Unknown", inplace=True)

print("\nCleaned Data:")
print(df)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned dataset saved as cleaned_data.csv")