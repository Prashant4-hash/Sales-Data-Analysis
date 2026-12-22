import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)

# ---------------------------------------------------------
# STEP 1: Create a Realistic Messy Dataset (sales_raw.csv)
# ---------------------------------------------------------
np.random.seed(42)
n_rows = 200

data = {
    "Order_ID": np.random.randint(1000, 1180, n_rows),
    "Order_Date": pd.date_range(start="2025-01-01", periods=n_rows, freq="2D").astype(str),
    "Category": np.random.choice(["Electronics", "electronics ", "Furniture", "Office Supplies", None], n_rows, p=[0.35, 0.05, 0.25, 0.30, 0.05]),
    "Region": np.random.choice(["North", "South", "East", "West"], n_rows),
    "Quantity": np.random.choice([1, 2, 3, 4, 5, np.nan], n_rows, p=[0.3, 0.25, 0.2, 0.1, 0.1, 0.05]),
    "Unit_Price": np.random.uniform(20, 500, n_rows).round(2),
}

df_raw = pd.DataFrame(data)
# Inject duplicates and negative/outlier values
df_raw = pd.concat([df_raw, df_raw.iloc[:10]], ignore_index=True)
df_raw.loc[5, "Unit_Price"] = -50.0  # Erroneous negative price
df_raw.to_csv("sales_raw.csv", index=False)

# ---------------------------------------------------------
# STEP 2: Data Cleaning
# ---------------------------------------------------------
df = pd.read_csv("sales_raw.csv")
print(f"Raw shape: {df.shape}")

# 1. Remove duplicate orders
df = df.drop_duplicates()

# 2. Standardize text formatting (strip whitespace & title case)
df["Category"] = df["Category"].str.strip().str.title()

# 3. Handle missing values
df["Category"] = df["Category"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

# 4. Fix invalid numerical values (remove negative prices)
df = df[df["Unit_Price"] > 0]

# 5. Convert dates & engineer features
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
df["Total_Sales"] = (df["Quantity"] * df["Unit_Price"]).round(2)

# Save cleaned dataset
df.to_csv("sales_cleaned.csv", index=False)
print(f"Cleaned shape: {df.shape}")
print("\nKey Summary Metrics:")
print(f"- Total Revenue: ${df['Total_Sales'].sum():,.2f}")
print(f"- Average Order Value: ${df['Total_Sales'].mean():,.2f}")
print(f"- Top Category: {df.groupby('Category')['Total_Sales'].sum().idxmax()}")

# ---------------------------------------------------------
# STEP 3: Visualize Key Trends
# ---------------------------------------------------------
# Chart 1: Monthly Sales Trend
monthly_sales = df.groupby("Month")["Total_Sales"].sum().reset_index()
plt.figure()
sns.lineplot(data=monthly_sales, x="Month", y="Total_Sales", marker="o", linewidth=2.5, color="#2563EB")
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("1_monthly_sales_trend.png", dpi=150)

# Chart 2: Revenue by Category
cat_sales = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False).reset_index()
plt.figure()
sns.barplot(
    data=cat_sales,
    x="Category",
    y="Total_Sales",
    hue="Category",
    palette="viridis",
    legend=False,
)

plt.title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Category")
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig("2_revenue_by_category.png", dpi=150)

# Chart 3: Revenue Distribution by Region
reg_sales = df.groupby("Region")["Total_Sales"].sum().reset_index()
plt.figure()
sns.barplot(
    data=reg_sales,
    x="Region",
    y="Total_Sales",
    hue="Region",
    palette="magma",
    legend=False,
)

plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig("3_revenue_by_region.png", dpi=150)

print("\nCharts saved successfully!")
