import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"
TABLE_DIR = BASE_DIR / "outputs" / "tables"

df = pd.read_csv(DATA_FILE)

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# ============================================================
# 1. Customer Analysis
# ============================================================

customer = (
    df.groupby(["Customer ID", "Customer Name"])
    .agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)

customer["Profit_Margin_%"] = (
    customer["Profit"] / customer["Sales"] * 100
)

customer.sort_values(
    "Profit",
    ascending=False
).to_csv(
    TABLE_DIR / "customer_analysis.csv",
    index=False
)

# ============================================================
# 2. Regional Analysis
# ============================================================

region = (
    df.groupby("Region")
    .agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)

region["Profit_Margin_%"] = (
    region["Profit"] / region["Sales"] * 100
)

region.sort_values(
    "Profit",
    ascending=False
).to_csv(
    TABLE_DIR / "region_analysis.csv",
    index=False
)

# ============================================================
# 3. State Analysis
# ============================================================

state = (
    df.groupby("State/Province")
    .agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

state["Profit_Margin_%"] = (
    state["Profit"] / state["Sales"] * 100
)

state.sort_values(
    "Profit",
    ascending=False
).to_csv(
    TABLE_DIR / "state_analysis.csv",
    index=False
)

# ============================================================
# 4. Product Analysis
# ============================================================

product = (
    df.groupby(["Product ID", "Product Name"])
    .agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)

product["Profit_Margin_%"] = (
    product["Profit"] / product["Sales"] * 100
)

product.sort_values(
    "Profit",
    ascending=False
).to_csv(
    TABLE_DIR / "product_analysis.csv",
    index=False
)

# ============================================================
# 5. Segment Analysis
# ============================================================

segment = (
    df.groupby("Segment")
    .agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)

segment["Profit_Margin_%"] = (
    segment["Profit"] / segment["Sales"] * 100
)

segment.to_csv(
    TABLE_DIR / "segment_analysis.csv",
    index=False
)

# ============================================================
# Console Summary
# ============================================================

print("\n==============================")
print("DEEP ANALYSIS COMPLETE")
print("==============================")

print("\nTOP 10 CUSTOMERS BY PROFIT")
print(
    customer.nlargest(10, "Profit")[
        ["Customer Name", "Orders", "Sales", "Profit", "Profit_Margin_%"]
    ].round(2).to_string(index=False)
)

print("\nREGIONAL PERFORMANCE")
print(
    region.round(2).to_string(index=False)
)

print("\nTOP 10 PRODUCTS BY PROFIT")
print(
    product.nlargest(10, "Profit")[
        ["Product Name", "Orders", "Sales", "Profit", "Profit_Margin_%"]
    ].round(2).to_string(index=False)
)

print("\nSEGMENT PERFORMANCE")
print(
    segment.round(2).to_string(index=False)
)

print("\nReports saved to:")
print(TABLE_DIR)
