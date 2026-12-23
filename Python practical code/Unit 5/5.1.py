# Name: Vicky Sao
# Roll No: RU-25-10713
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Step 1: Create sales dataset
data = {
    "Order_ID": list(range(101, 116)) + [101, 102],
    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-01", "2026-12-02"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "North", "South"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Shoes",
        "Wheat", "Tablet", "Jeans", "Sugar", "Mouse",
        "Jacket", "Oil", "Keyboard", "Tshirt", "Salt",
        "Laptop", "Shirt"
    ],
    "Units_Sold": [
        2, 5, 10, np.nan, 3, 8, 4, 6, 12,
        5, 2, 7, 3, 4, 9, 2, 5
    ],
    "Unit_Price": [
        40000, 800, 50, 15000, np.nan, 45, 20000,
        1200, 40, 500, 2500, 150, 700, 600, 30,
        40000, 800
    ]
}

df = pd.DataFrame(data)

print("===== ORIGINAL DATA =====")
print(df)

# Step 2: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 3: Remove duplicate rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# Step 4: Fill missing numeric values using median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Step 5: Fill missing categorical values using mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

# Step 6: Calculate Total Sales using Series
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n===== CLEANED DATA =====")
print(df)

# Step 7: Data alignment demonstration
series1 = pd.Series([100, 200, 300], index=["A", "B", "C"])
series2 = pd.Series([10, 20, 30], index=["B", "C", "D"])

print("\nSeries 1:")
print(series1)

print("\nSeries 2:")
print(series2)

print("\nSeries Addition with Alignment:")
print(series1 + series2)

# Step 8: Using loc and iloc
print("\nUsing loc:")
print(df.loc[0:4, ["Product", "Total_Sales"]])

print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Step 9: Group by Region
print("\n===== REGION WISE SUMMARY =====")

region_summary = df.groupby("Region").agg(
    {
        "Total_Sales": ["sum", "mean", "count"]
    }
)

print(region_summary)

# Step 10: Group by Category
print("\n===== CATEGORY WISE SUMMARY =====")

category_summary = df.groupby("Category").agg(
    {
        "Total_Sales": ["sum", "mean", "count"]
    }
)

print(category_summary)

# Step 11: Statistical description
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

print("\nProgram Completed Successfully!")