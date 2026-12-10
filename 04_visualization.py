
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("SALES DATA VISUALIZATION")

os.makedirs("graphs", exist_ok=True)

sns.set_theme(style="whitegrid")

# Load datasets
daily = pd.read_csv("output/daily_sales.csv")
monthly = pd.read_csv("output/monthly_sales.csv")
product = pd.read_csv("output/product_sales.csv")
city = pd.read_csv("output/city_sales.csv")
purchase = pd.read_csv("output/purchase_sales.csv")

# Convert Date column
daily["Date"] = pd.to_datetime(daily["Date"])

# 1. Daily Sales
plt.figure(figsize=(12, 5))
plt.plot(daily["Date"], daily["Sales"])
plt.title("Daily Sales")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/daily_sales.png", dpi=300)
plt.close()

# 2. Monthly Sales
plt.figure(figsize=(12, 5))
plt.plot(monthly["Month"], monthly["Sales"], marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/monthly_sales.png", dpi=300)
plt.close()

# 3. Product Sales
plt.figure(figsize=(10, 6))
sns.barplot(data=product, x="Product", y="Sales")
plt.title("Product-wise Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/product_sales.png", dpi=300)
plt.close()

# 4. City Sales
plt.figure(figsize=(10, 6))
sns.barplot(data=city, x="City", y="Sales")
plt.title("City-wise Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/city_sales.png", dpi=300)
plt.close()

# 5. Purchase Type Sales
plt.figure(figsize=(8, 5))
sns.barplot(data=purchase, x="Purchase Type", y="Sales")
plt.title("Purchase Type-wise Sales")
plt.tight_layout()
plt.savefig("graphs/purchase_sales.png", dpi=300)
plt.close()

# 6. Sales Trend
plt.figure(figsize=(12, 5))
plt.plot(
    daily["Date"],
    daily["Sales"].rolling(30, min_periods=1).mean()
)
plt.title("30-Day Sales Trend")
plt.xlabel("Date")
plt.ylabel("Average Sales")
plt.tight_layout()
plt.savefig("graphs/sales_trend.png", dpi=300)
plt.close()

print("\nALL GRAPHS CREATED SUCCESSFULLY!")
print("Check the graphs folder.")
