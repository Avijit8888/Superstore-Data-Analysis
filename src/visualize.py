import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# Superstore Data Analysis — Visualization
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"
CHART_DIR = BASE_DIR / "outputs" / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)

# Load data
df = pd.read_csv(DATA_FILE)

df["Order Date"] = pd.to_datetime(df["Order Date"])

# ============================================================
# 1. Monthly Sales & Profit
# ============================================================

monthly = (
    df.groupby(df["Order Date"].dt.to_period("M"))
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

monthly["Order Date"] = monthly["Order Date"].astype(str)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly["Order Date"],
    monthly["Sales"],
    label="Sales"
)

plt.plot(
    monthly["Order Date"],
    monthly["Profit"],
    label="Profit"
)

plt.title("Monthly Sales and Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.xticks(rotation=90)
plt.legend()
plt.tight_layout()

plt.savefig(
    CHART_DIR / "monthly_sales_profit.png",
    dpi=150
)

plt.close()

# ============================================================
# 2. Profit by Sub-category
# ============================================================

subcategory = (
    df.groupby("Sub-Category")["Profit"]
    .sum()
    .sort_values()
)

plt.figure(figsize=(10, 7))

subcategory.plot(kind="barh")

plt.title("Profit by Sub-category")
plt.xlabel("Profit")
plt.ylabel("Sub-category")
plt.tight_layout()

plt.savefig(
    CHART_DIR / "profit_by_subcategory.png",
    dpi=150
)

plt.close()

# ============================================================
# 3. Discount vs Profit
# ============================================================

plt.figure(figsize=(9, 6))

plt.scatter(
    df["Discount"],
    df["Profit"],
    alpha=0.35
)

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.tight_layout()

plt.savefig(
    CHART_DIR / "discount_vs_profit.png",
    dpi=150
)

plt.close()

# ============================================================
# 4. Category Profit Margin
# ============================================================

category = (
    df.groupby("Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

category["Profit_Margin_%"] = (
    category["Profit"] /
    category["Sales"] * 100
)

plt.figure(figsize=(8, 6))

category["Profit_Margin_%"].plot(
    kind="bar"
)

plt.title("Profit Margin by Category")
plt.xlabel("Category")
plt.ylabel("Profit Margin (%)")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    CHART_DIR / "category_profit_margin.png",
    dpi=150
)

plt.close()

print("================================")
print("VISUALIZATION COMPLETE")
print("================================")
print(f"Charts saved to: {CHART_DIR}")
