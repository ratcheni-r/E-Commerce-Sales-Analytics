import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_dataset.csv")

# Convert purchase date to datetime
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

print("=" * 60)
print("E-COMMERCE SALES ANALYSIS")
print("=" * 60)

# ---------------- KPIs ----------------
print("\n----- KPI SUMMARY -----")

print("Total Orders:", df["order_id"].nunique())
print("Total Customers:", df["customer_unique_id"].nunique())
print("Total Revenue: ₹{:,.2f}".format(df["payment_value"].sum()))
print("Average Order Value: ₹{:.2f}".format(df["payment_value"].sum()/df["order_id"].nunique()))
print("Average Review Score:", round(df["review_score"].mean(),2))

# ---------------- Monthly Revenue ----------------
print("\n----- MONTHLY REVENUE -----")

monthly_sales = df.groupby(df["order_purchase_timestamp"].dt.to_period("M"))["payment_value"].sum()

print(monthly_sales)

# ---------------- Top 10 Product Categories ----------------
print("\n----- TOP 10 PRODUCT CATEGORIES -----")

top_categories = df.groupby("product_category_name_english")["payment_value"].sum().sort_values(ascending=False).head(10)

print(top_categories)

# ---------------- Top 10 States ----------------
print("\n----- TOP 10 STATES -----")

top_states = df.groupby("customer_state")["payment_value"].sum().sort_values(ascending=False).head(10)

print(top_states)

# ---------------- Payment Methods ----------------
print("\n----- PAYMENT METHODS -----")

payment_methods = df["payment_type"].value_counts()

print(payment_methods)

# ---------------- Review Score Distribution ----------------
print("\n----- REVIEW SCORES -----")

review_scores = df["review_score"].value_counts().sort_index()

print(review_scores)

# ---------------- Delivery Time ----------------

df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])
delivery_days = (
    df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
).dt.days

print("\nAverage Delivery Days:", round(delivery_days.mean(),2))