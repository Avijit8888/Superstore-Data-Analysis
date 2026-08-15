import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"

df = pd.read_csv(DATA_FILE)

# ============================================================
# CUSTOMER CONCENTRATION
# ============================================================

customer = (
    df.groupby(["Customer ID", "Customer Name"])
    .agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

total_profit = customer["Profit"].sum()

top10_customers = customer.nlargest(10, "Profit").copy()

top10_profit = top10_customers["Profit"].sum()

customer_concentration = (
    top10_profit / total_profit * 100
)

print("\n==============================")
print("CUSTOMER PROFIT CONCENTRATION")
print("==============================")

print(
    f"Total Profit: ${total_profit:,.2f}"
)

print(
    f"Top 10 Customer Profit: ${top10_profit:,.2f}"
)

print(
    f"Top 10 Profit Share: {customer_concentration:.2f}%"
)

# ============================================================
# PRODUCT CONCENTRATION
# ============================================================

product = (
    df.groupby(["Product ID", "Product Name"])
    .agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

top10_products = product.nlargest(10, "Profit").copy()

top10_product_profit = top10_products["Profit"].sum()

product_concentration = (
    top10_product_profit / total_profit * 100
)

print("\n==============================")
print("PRODUCT PROFIT CONCENTRATION")
print("==============================")

print(
    f"Top 10 Product Profit: ${top10_product_profit:,.2f}"
)

print(
    f"Top 10 Product Profit Share: {product_concentration:.2f}%"
)

# ============================================================
# LOSS-MAKING CUSTOMERS
# ============================================================

loss_customers = (
    customer[customer["Profit"] < 0]
    .sort_values("Profit")
)

print("\n==============================")
print("TOP 10 LOSS-MAKING CUSTOMERS")
print("==============================")

print(
    loss_customers.head(10).round(2).to_string(index=False)
)

# ============================================================
# LOSS-MAKING PRODUCTS
# ============================================================

loss_products = (
    product[product["Profit"] < 0]
    .sort_values("Profit")
)

print("\n==============================")
print("TOP 10 LOSS-MAKING PRODUCTS")
print("==============================")

print(
    loss_products.head(10).round(2).to_string(index=False)
)

# ============================================================
# NEGATIVE PROFIT ORDERS
# ============================================================

negative_orders = df[df["Profit"] < 0]

negative_profit = negative_orders["Profit"].sum()

print("\n==============================")
print("LOSS-MAKING ORDER LINES")
print("==============================")

print(
    f"Loss-making lines: {len(negative_orders):,}"
)

print(
    f"Loss generated: ${negative_profit:,.2f}"
)

print(
    f"Percentage of lines: "
    f"{len(negative_orders) / len(df) * 100:.2f}%"
)

# ============================================================
# SAVE REPORTS
# ============================================================

OUTPUT_DIR = BASE_DIR / "outputs" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

loss_customers.to_csv(
    OUTPUT_DIR / "loss_customers.csv",
    index=False
)

loss_products.to_csv(
    OUTPUT_DIR / "loss_products.csv",
    index=False
)

print("\nReports saved to:")
print(OUTPUT_DIR)
