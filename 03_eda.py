
import pandas as pd
import os

print("SALES EXPLORATORY DATA ANALYSIS")

data = pd.read_csv("output/cleaned_sales.csv")

# Convert Date column
data["Date"] = pd.to_datetime(data["Date"])

os.makedirs("output", exist_ok=True)

# Total business performance
print("\nBUSINESS SUMMARY")

print("Total Revenue:", round(data["Sales"].sum(), 2))
print("Total Orders:", data["Order ID"].nunique())
print("Total Quantity:", data["Quantity"].sum())
print("Total Products:", data["Product"].nunique())

# Product-wise sales
product_sales = data.groupby("Product")["Sales"].sum()

print("\nPRODUCT-WISE SALES")
print(product_sales)

# City-wise sales
city_sales = data.groupby("City")["Sales"].sum()

print("\nCITY-WISE SALES")
print(city_sales)

# Purchase type-wise sales
purchase_sales = data.groupby("Purchase Type")["Sales"].sum()

print("\nPURCHASE TYPE-WISE SALES")
print(purchase_sales)

# Payment method-wise sales
payment_sales = data.groupby("Payment Method")["Sales"].sum()

print("\nPAYMENT METHOD-WISE SALES")
print(payment_sales)

# Manager-wise sales
manager_sales = data.groupby("Manager")["Sales"].sum()

print("\nMANAGER-WISE SALES")
print(manager_sales)

# Daily sales
daily_sales = data.groupby(
    data["Date"].dt.normalize()
)["Sales"].sum().reset_index()

daily_sales.columns = ["Date", "Sales"]

# Fill missing dates
all_dates = pd.date_range(
    daily_sales["Date"].min(),
    daily_sales["Date"].max(),
    freq="D"
)

daily_sales = (
    daily_sales.set_index("Date")
    .reindex(all_dates, fill_value=0)
    .rename_axis("Date")
    .reset_index()
)

# Monthly sales
monthly_sales = daily_sales.copy()

monthly_sales["Month"] = (
    monthly_sales["Date"].dt.to_period("M").astype(str)
)

monthly_sales = monthly_sales.groupby(
    "Month"
)["Sales"].sum().reset_index()

# Save analysis files
product_sales.to_csv("output/product_sales.csv")
city_sales.to_csv("output/city_sales.csv")
purchase_sales.to_csv("output/purchase_sales.csv")
payment_sales.to_csv("output/payment_sales.csv")
manager_sales.to_csv("output/manager_sales.csv")

daily_sales.to_csv("output/daily_sales.csv", index=False)
monthly_sales.to_csv("output/monthly_sales.csv", index=False)

print("\nDAILY SALES")
print(daily_sales.head())

print("\nMONTHLY SALES")
print(monthly_sales.head())

print("\nEDA COMPLETED SUCCESSFULLY!")
