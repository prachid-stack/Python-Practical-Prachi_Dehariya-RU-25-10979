# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 5 | Question: 5.3
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def run_analytics_dashboard():
    base_dir = Path(__file__).parent

    df = pd.DataFrame(
        {
            "month": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
            "region": ["North", "South", "East", "West", "North", "South"],
            "revenue": [110000, 95000, 125000, 108000, 142000, 160000],
            "units": [18, 22, 20, 19, 27, 31],
            "margin": [0.21, 0.18, 0.24, 0.19, 0.26, 0.28],
        }
    )

    region_totals = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    trend = np.polyfit(np.arange(len(df)), df["revenue"], 1)
    trend_line = np.polyval(trend, np.arange(len(df)))

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle(
        "Sales Analytics Dashboard — Prachi Dehariya (RU-25-10979)",
        fontsize=14,
        fontweight="bold",
    )

    # 1. Revenue by region
    axes[0, 0].bar(region_totals.index, region_totals.values, color="#2563eb")
    axes[0, 0].set_title("Revenue by Region")
    axes[0, 0].set_ylabel("Revenue")
    axes[0, 0].grid(axis="y", linestyle="--", alpha=0.4)

    # 2. Monthly revenue + linear trend
    axes[0, 1].plot(df["month"], df["revenue"], marker="o", label="Actual")
    axes[0, 1].plot(df["month"], trend_line, linestyle="--", label="Trend")
    axes[0, 1].set_title("Monthly Revenue Trend")
    axes[0, 1].set_ylabel("Revenue")
    axes[0, 1].legend()
    axes[0, 1].grid(True, linestyle="--", alpha=0.4)

    # 3. Units vs revenue scatter
    axes[1, 0].scatter(
        df["units"],
        df["revenue"],
        c=df["margin"],
        cmap="viridis",
        s=90,
        edgecolors="black",
    )
    axes[1, 0].set_title("Units vs Revenue (Color = Margin)")
    axes[1, 0].set_xlabel("Units Sold")
    axes[1, 0].set_ylabel("Revenue")
    axes[1, 0].grid(True, linestyle="--", alpha=0.4)

    # 4. Profit margin distribution
    axes[1, 1].hist(df["margin"], bins=5, color="#0d9488", edgecolor="black")
    axes[1, 1].set_title("Margin Distribution")
    axes[1, 1].set_xlabel("Margin")
    axes[1, 1].set_ylabel("Frequency")
    axes[1, 1].grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    output_path = base_dir / "dashboard.png"
    plt.savefig(output_path, dpi=150)
    plt.close(fig)

    print("Saved dashboard to:", output_path)


if __name__ == "__main__":
    run_analytics_dashboard()