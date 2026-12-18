# ===============================================================
# Name        : Ankush Nath Sharma
# Roll Number : RU-25-11809
# Section     : 3F
# Unit        : 5
# Question No : 5.1
# Title       : Sales Data Cleaning & Analysis with Pandas
# ===============================================================
"""Builds a sales DataFrame (17 rows incl. 2 duplicates and several NaNs), cleans it,
computes Total_Sales and prints loc/iloc filters, groupby+agg summaries and describe()."""

import numpy as np
import pandas as pd

pd.set_option("display.width", 130)
pd.set_option("display.max_columns", 20)


def build_dataframe():
    rows = [
        ("T1001", "2026-01-05", "North", "Electronics", "Laptop", 2, 55000.0),
        ("T1002", "2026-01-09", "South", "Furniture", "Office Chair", 5, 6500.0),
        ("T1003", "2026-01-14", "East", "Stationery", "Notebook Pack", 40, 180.0),
        ("T1004", "2026-01-21", "West", "Electronics", "Smartphone", np.nan, 24000.0),
        ("T1005", "2026-02-02", "North", "Furniture", "Study Desk", 3, 9500.0),
        ("T1006", "2026-02-11", "South", "Electronics", "Headphones", 12, np.nan),
        ("T1007", "2026-02-18", "East", "Stationery", "Pen Box", 60, 120.0),
        ("T1008", "2026-02-25", None, "Electronics", "Tablet", 4, 31000.0),
        ("T1009", "2026-03-03", "West", "Furniture", "Bookshelf", 2, 8200.0),
        ("T1010", "2026-03-12", "North", "Stationery", "Marker Set", 25, 350.0),
        ("T1011", "2026-03-19", "South", None, "Monitor", 6, 12500.0),
        ("T1012", "2026-03-27", "East", "Electronics", "Keyboard", 15, 1800.0),
        ("T1013", "2026-04-04", "West", "Stationery", "File Folder", np.nan, 95.0),
        ("T1014", "2026-04-15", "North", "Furniture", "Sofa", 1, np.nan),
        ("T1015", "2026-04-22", "South", "Electronics", "Router", 10, 2800.0),
        ("T1003", "2026-01-14", "East", "Stationery", "Notebook Pack", 40, 180.0),   # duplicate
        ("T1009", "2026-03-03", "West", "Furniture", "Bookshelf", 2, 8200.0),        # duplicate
    ]
    cols = ["Transaction_ID", "Date", "Region", "Category", "Product", "Quantity", "Unit_Price"]
    df = pd.DataFrame(rows, columns=cols)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def main():
    df = build_dataframe()
    print("=== RAW DATA ===")
    print(df)
    print(f"\nShape: {df.shape} | Duplicate rows: {df.duplicated().sum()}")
    print("\nMissing values per column:")
    print(df.isna().sum())

    # ---- cleaning ----
    df = df.drop_duplicates().reset_index(drop=True)
    print(f"\nAfter drop_duplicates -> shape {df.shape}")

    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median()).round().astype(int)
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
    print("Missing values after imputation (median for numeric, mode for categorical):")
    print(df.isna().sum().to_string())

    # ---- Series arithmetic ----
    df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]
    print("\n=== CLEANED DATA (with Total_Sales) ===")
    print(df)

    # ---- loc / iloc ----
    print("\n=== loc: Total_Sales > 50,000 ===")
    print(df.loc[df["Total_Sales"] > 50000, ["Transaction_ID", "Region", "Category", "Total_Sales"]])
    print("\n=== loc: Region == 'North' and Category == 'Furniture' ===")
    print(df.loc[(df["Region"] == "North") & (df["Category"] == "Furniture")])
    print("\n=== iloc: first 5 rows, columns 0, 2, 3 and last ===")
    print(df.iloc[:5, [0, 2, 3, -1]])
    print("\n=== iloc: last 3 rows ===")
    print(df.iloc[-3:])

    # ---- groupby + agg ----
    agg_spec = dict(Total_Sum=("Total_Sales", "sum"), Total_Mean=("Total_Sales", "mean"),
                    Transactions=("Total_Sales", "count"))
    print("\n=== groupby Region ===")
    print(df.groupby("Region").agg(**agg_spec).round(2))
    print("\n=== groupby Category ===")
    print(df.groupby("Category").agg(**agg_spec).round(2))
    print("\n=== groupby Region + Category ===")
    print(df.groupby(["Region", "Category"]).agg(**agg_spec).round(2))

    print("\n=== describe() ===")
    print(df.describe().round(2))


if __name__ == "__main__":
    main()
