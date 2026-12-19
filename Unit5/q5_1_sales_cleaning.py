# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 5 | Question: 5.1
import numpy as np
import pandas as pd


def run_sales_cleaning():
    raw_rows = [
        {"order_id": 101, "region": "North", "category": "Laptop", "qty": 2, "price": 55000, "discount": 0.05},
        {"order_id": 102, "region": "South", "category": "Mouse", "qty": 5, "price": 800, "discount": 0.0},
        {"order_id": 102, "region": "South", "category": "Mouse", "qty": 5, "price": 800, "discount": 0.0},
        {"order_id": 103, "region": "East", "category": "Desk", "qty": None, "price": 12000, "discount": 0.10},
        {"order_id": 104, "region": "West", "category": "Monitor", "qty": 3, "price": None, "discount": 0.15},
        {"order_id": 105, "region": "North", "category": "Chair", "qty": 4, "price": 7500, "discount": None},
    ]

    df = pd.DataFrame(raw_rows).drop_duplicates(subset=["order_id"], keep="first").copy()
    df["qty"] = df["qty"].fillna(1)
    df["discount"] = df["discount"].fillna(0.0)
    price_medians = df.groupby("category")["price"].transform("median")
    df["price"] = df["price"].fillna(price_medians).fillna(df["price"].median())

    df["revenue"] = df["qty"] * df["price"] * (1 - df["discount"])
    df["revenue_tier"] = np.where(
        df["revenue"] >= 50000,
        "High",
        np.where(df["revenue"] >= 10000, "Medium", "Low"),
    )

    summary = df.groupby("region", as_index=False)["revenue"].agg(["count", "sum", "mean"])
    pivot = pd.pivot_table(
        df,
        values="revenue",
        index="region",
        columns="revenue_tier",
        aggfunc="sum",
        fill_value=0.0,
    )

    print("Cleaned rows:\n", df[["order_id", "region", "category", "revenue", "revenue_tier"]])
    print("\nRegion summary:\n", summary)
    print("\nRevenue pivot:\n", pivot)


if __name__ == "__main__":
    run_sales_cleaning()