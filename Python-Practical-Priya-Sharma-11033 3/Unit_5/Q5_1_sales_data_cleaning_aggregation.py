# Name: Priya Sharma
# Roll Number: 11033
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-03", "South", "Stationery", "Notebook", 10, 60],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 2, 1200],
    [1004, "2026-01-05", "West", "Furniture", "Chair", 1, 3500],
    [1005, "2026-01-06", "North", "Stationery", "Pen", 20, 15],
    [1006, "2026-01-07", "South", "Electronics", "Mouse", np.nan, 500],
    [1007, "2026-01-08", "East", "Furniture", "Desk", 2, np.nan],
    [1008, "2026-01-09", "West", "Stationery", "Notebook", 8, 60],
    [1009, "2026-01-10", "North", "Electronics", "Monitor", 1, 9000],
    [1010, "2026-01-11", "South", "Furniture", "Chair", 2, 3500],
    [1011, "2026-01-12", "East", "Stationery", "Pen", 15, 15],
    [1012, "2026-01-13", "West", "Electronics", "Keyboard", 3, 1200],
    [1013, "2026-01-14", "North", "Furniture", "Desk", 1, 7000],
    [1014, "2026-01-15", "South", "Stationery", "Notebook", 12, 60],
    [1015, "2026-01-16", "East", "Electronics", "Monitor", 2, 9000],
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1008, "2026-01-09", "West", "Stationery", "Notebook", 8, 60]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product",
           "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# Series arithmetic creates the Total_Sales column.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nRows selected with loc (first 5):")
print(df.loc[:, ["Order_ID", "Region", "Total_Sales"]].head())
print("\nRows selected with iloc (first 5):")
print(df.iloc[:5, :])

print("\n--- REGION SUMMARY ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- CATEGORY SUMMARY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
