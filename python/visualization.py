import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/processed/cleaned_dataset.csv")

# Convert date column
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

# Monthly Revenue
monthly_sales = (
    df.groupby(df["order_purchase_timestamp"].dt.to_period("M"))["payment_value"]
    .sum()
)

monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12,6))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("images/monthly_revenue.png")

plt.show()
# -------------------------------
# Top 10 Product Categories
# -------------------------------

top_categories = (
    df.groupby("product_category_name_english")["payment_value"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,6))
plt.bar(top_categories.index, top_categories.values)

plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Product Category")
plt.ylabel("Revenue")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("images/top_categories.png")

plt.show()
# -------------------------------
# Revenue by State
# -------------------------------

state_sales = (
    df.groupby("customer_state")["payment_value"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,5))
plt.bar(state_sales.index, state_sales.values)

plt.title("Top 10 States by Revenue")
plt.xlabel("State")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("images/revenue_by_state.png")

plt.show()