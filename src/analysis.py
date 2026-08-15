import pandas as pd
from pathlib import Path

# ============================================================
# Superstore Data Analysis
# ============================================================

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
TABLE_DIR = OUTPUT_DIR / "tables"

TABLE_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# 1. Load data
# ------------------------------------------------------------

print("Loading dataset...")

df = pd.read_csv(DATA_FILE)

print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")

# ------------------------------------------------------------
# 2. Data preparation
# ------------------------------------------------------------

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# ------------------------------------------------------------
# 3. Data quality report
# ------------------------------------------------------------

quality = pd.DataFrame({
    "Column": df.columns,
    "Data_Type": df.dtypes.astype(str).values,
    "Missing_Values": df.isna().sum().values,
    "Unique_Values": df.nunique().values
})

quality.to_csv(TABLE_DIR / "data_quality.csv", index=False)

print("\nData quality report saved.")

# ------------------------------------------------------------
# 4. Overall KPIs
# ------------------------------------------------------------

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
unique_orders = df["Order ID"].nunique()
unique_customers = df["Customer ID"].nunique()

profit_margin = total_profit / total_sales * 100

kpis = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Quantity",
        "Unique Orders",
        "Unique Customers",
        "Profit Margin (%)"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_quantity,
        unique_orders,
        unique_customers,
        profit_margin
    ]
})

kpis.to_csv(TABLE_DIR / "kpis.csv", index=False)

print("\n=== OVERALL KPIs ===")
print(kpis.to_string(index=False))

# ------------------------------------------------------------
# 5. Discount analysis
# ------------------------------------------------------------

discount_analysis = (
    df.groupby("Discount")
    .agg(
        Order_Lines=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Avg_Profit=("Profit", "mean")
    )
    .reset_index()
)

discount_analysis["Profit_Margin_%"] = (
    discount_analysis["Profit"] /
    discount_analysis["Sales"] * 100
)

discount_analysis.to_csv(
    TABLE_DIR / "discount_analysis.csv",
    index=False
)

# ------------------------------------------------------------
# 6. Category analysis
# ------------------------------------------------------------

category_analysis = (
    df.groupby("Category")
    .agg(
        Order_Lines=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)

category_analysis["Profit_Margin_%"] = (
    category_analysis["Profit"] /
    category_analysis["Sales"] * 100
)

category_analysis.to_csv(
    TABLE_DIR / "category_analysis.csv",
    index=False
)

# ------------------------------------------------------------
# 7. Sub-category analysis
# ------------------------------------------------------------

subcategory_analysis = (
    df.groupby("Sub-Category")
    .agg(
        Order_Lines=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

subcategory_analysis["Profit_Margin_%"] = (
    subcategory_analysis["Profit"] /
    subcategory_analysis["Sales"] * 100
)

subcategory_analysis = subcategory_analysis.sort_values(
    "Profit"
)

subcategory_analysis.to_csv(
    TABLE_DIR / "subcategory_analysis.csv",
    index=False
)

# ------------------------------------------------------------
# 8. Monthly analysis
# ------------------------------------------------------------

df["Year_Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_analysis = (
    df.groupby("Year_Month")
    .agg(
        Unique_Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

monthly_analysis["Profit_Margin_%"] = (
    monthly_analysis["Profit"] /
    monthly_analysis["Sales"] * 100
)

monthly_analysis.to_csv(
    TABLE_DIR / "monthly_analysis.csv",
    index=False
)

# ------------------------------------------------------------
# 9. Yearly analysis
# ------------------------------------------------------------

df["Year"] = df["Order Date"].dt.year

yearly_analysis = (
    df.groupby("Year")
    .agg(
        Unique_Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

yearly_analysis["Profit_Margin_%"] = (
    yearly_analysis["Profit"] /
    yearly_analysis["Sales"] * 100
)

yearly_analysis.to_csv(
    TABLE_DIR / "yearly_analysis.csv",
    index=False
)

# ------------------------------------------------------------
# 10. Correlation analysis
# ------------------------------------------------------------

correlations = pd.DataFrame({
    "Variable": [
        "Discount vs Profit",
        "Discount vs Sales"
    ],
    "Correlation": [
        df["Discount"].corr(df["Profit"]),
        df["Discount"].corr(df["Sales"])
    ]
})

correlations.to_csv(
    TABLE_DIR / "correlations.csv",
    index=False
)

# ------------------------------------------------------------
# Finished
# ------------------------------------------------------------

print("\n================================")
print("ANALYSIS COMPLETE")
print("================================")

print(f"Reports saved to: {TABLE_DIR}")
