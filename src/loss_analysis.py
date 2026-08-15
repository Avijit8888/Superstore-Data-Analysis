import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"

df = pd.read_csv(DATA_FILE)

# Create profit status
df["Profit_Status"] = df["Profit"].apply(
    lambda x: "Loss" if x < 0 else "Profit"
)

# ============================================================
# 1. Loss vs Profit comparison
# ============================================================

comparison = (
    df.groupby("Profit_Status")
    .agg(
        Lines=("Profit", "size"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Avg_Sales=("Sales", "mean"),
        Avg_Discount=("Discount", "mean"),
        Avg_Profit=("Profit", "mean")
    )
)

comparison["Line_Share_%"] = (
    comparison["Lines"] / len(df) * 100
)

comparison["Profit_Margin_%"] = (
    comparison["Profit"] /
    comparison["Sales"] * 100
)

print("\n==============================")
print("PROFIT vs LOSS COMPARISON")
print("==============================")

print(comparison.round(2).to_string())

# ============================================================
# 2. Discount distribution by profit status
# ============================================================

discount_status = (
    df.groupby(["Profit_Status", "Discount"])
    .agg(
        Lines=("Profit", "size"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

print("\n==============================")
print("DISCOUNT BY PROFIT STATUS")
print("==============================")

print(
    discount_status.round(2).to_string(index=False)
)

# ============================================================
# 3. Category + profit status
# ============================================================

category_status = (
    df.groupby(["Category", "Profit_Status"])
    .agg(
        Lines=("Profit", "size"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Avg_Discount=("Discount", "mean")
    )
    .reset_index()
)

print("\n==============================")
print("CATEGORY + PROFIT STATUS")
print("==============================")

print(
    category_status.round(2).to_string(index=False)
)

# ============================================================
# 4. Sub-category loss rate
# ============================================================

subcategory_status = (
    df.groupby("Sub-Category")
    .agg(
        Lines=("Profit", "size"),
        Loss_Lines=("Profit", lambda x: (x < 0).sum()),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Avg_Discount=("Discount", "mean")
    )
    .reset_index()
)

subcategory_status["Loss_Rate_%"] = (
    subcategory_status["Loss_Lines"] /
    subcategory_status["Lines"] * 100
)

subcategory_status["Profit_Margin_%"] = (
    subcategory_status["Profit"] /
    subcategory_status["Sales"] * 100
)

subcategory_status = subcategory_status.sort_values(
    "Loss_Rate_%",
    ascending=False
)

print("\n==============================")
print("SUB-CATEGORY LOSS RATE")
print("==============================")

print(
    subcategory_status.round(2).to_string(index=False)
)

# ============================================================
# Save reports
# ============================================================

OUTPUT_DIR = BASE_DIR / "outputs" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

comparison.to_csv(
    OUTPUT_DIR / "profit_vs_loss.csv"
)

discount_status.to_csv(
    OUTPUT_DIR / "discount_profit_status.csv",
    index=False
)

category_status.to_csv(
    OUTPUT_DIR / "category_profit_status.csv",
    index=False
)

subcategory_status.to_csv(
    OUTPUT_DIR / "subcategory_loss_rate.csv",
    index=False
)

print("\nReports saved.")
