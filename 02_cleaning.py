
import pandas as pd
import os

print("SALES DATA CLEANING")

data = pd.read_csv("dataset/sales_data.csv")

os.makedirs("output", exist_ok=True)

print("\nBEFORE CLEANING")
print("Records:", len(data))
print("Missing Values:")
print(data.isnull().sum())

# Remove duplicate rows
data = data.drop_duplicates()

# Convert Date column
data["Date"] = pd.to_datetime(
    data["Date"],
    errors="coerce"
)

# Create Sales column using Price and Quantity
data["Sales"] = (
    pd.to_numeric(data["Price"], errors="coerce") *
    pd.to_numeric(data["Quantity"], errors="coerce")
)

# Remove invalid dates and missing sales
data = data.dropna(subset=["Date", "Sales"])

# Save cleaned data
data.to_csv("output/cleaned_sales.csv", index=False)

print("\nAFTER CLEANING")
print("Records:", len(data))
print("Missing Values:")
print(data.isnull().sum())

print("\nCleaned dataset saved successfully!")
print("Location: output/cleaned_sales.csv")