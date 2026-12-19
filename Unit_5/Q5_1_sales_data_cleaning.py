# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 5 | Question: 5.1
# Sales data cleaning, Series arithmetic, indexing and aggregation.

import pandas as pd
import numpy as np

data = [
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-11-02", "South", "Stationery", "Notebook", 5, 80],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 1, 1200],
    [1004, "2026-11-04", "West", "Furniture", "Chair", 2, 2500],
    [1005, "2026-11-05", "North", "Stationery", "Pen", 10, 20],
    [1006, "2026-11-06", "South", "Electronics", "Headphones", 2, 900],
    [1007, "2026-11-07", "East", "Furniture", "Desk", 1, 4500],
    [1008, "2026-11-08", "West", "Stationery", "File", 4, 60],
    [1009, "2026-11-09", "North", "Electronics", "Webcam", 1, 1500],
    [1010, "2026-11-10", "South", "Furniture", "Shelf", 2, 1800],
    [1011, "2026-11-11", "East", "Stationery", "Marker", 6, 40],
    [1012, "2026-11-12", "West", "Electronics", "Speaker", 2, 1100],
    [1013, "2026-11-13", "North", "Furniture", "Table", 1, 5000],
    [1014, "2026-11-14", "South", "Stationery", "Diary", 3, 150],
    [1015, "2026-11-15", "East", "Electronics", "USB Drive", 4, 350],
    [1015, "2026-11-15", "East", "Electronics", "USB Drive", 4, 350],  # duplicate
    [1016, "2026-11-16", "West", "Furniture", "Stool", np.nan, 700],
    [1017, "2026-11-17", "North", np.nan, "Adapter", 3, np.nan]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df.to_csv("sales_raw.csv", index=False)

print("RAW DATA")
print(df.to_string(index=False))
df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# Series arithmetic with aligned indexes.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\nCLEANED DATA")
print(df.to_string(index=False))
print("\nloc (first three rows):\n", df.loc[0:2, ["Order_ID", "Product", "Total_Sales"]])
print("\niloc (first three rows):\n", df.iloc[0:3, 0:4])
print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe(include="all").to_string())
df.to_csv("sales_cleaned.csv", index=False)
print("\nSaved sales_raw.csv and sales_cleaned.csv")
