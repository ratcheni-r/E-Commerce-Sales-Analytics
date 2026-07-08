import pandas as pd

# Load the merged dataset
df = pd.read_csv("data/processed/master_dataset.csv")

# Display information about the dataset
print("\nDataset Information")
print(df.info())

# Display missing values
print("\nMissing Values")
print(df.isnull().sum())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Convert date columns into datetime format
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# Save cleaned dataset
df.to_csv("data/processed/cleaned_dataset.csv", index=False)

print("\nCleaning completed successfully!")
print("Final Shape:", df.shape)