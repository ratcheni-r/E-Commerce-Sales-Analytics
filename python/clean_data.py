import pandas as pd

# Load master dataset
df = pd.read_csv("data/processed/master_dataset.csv")

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

df.drop_duplicates(inplace=True)

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df.to_csv("data/processed/cleaned_dataset.csv", index=False)

print("\nCleaning completed successfully!")
print("Final Shape:", df.shape)