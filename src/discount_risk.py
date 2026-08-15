import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "tables"

df = pd.read_csv(DATA_FILE)

# ============================================================
# DISCOUNT RISK ANALYSIS
# ============================================================

risk = (
    df.groupby(["Sub-Category", "Discount"])
    .agg(
        Lines=("Profit", "size"),
        Loss_Lines=("Profit", lambda x: (x < 0).sum()),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Avg_Profit=("Profit", "mean")
    )
    .reset_index()
)

risk["Loss_Rate_%"] = (
    risk["Loss_Lines"] / risk["Lines"] * 100
)

risk["Profit_Margin_%"] = (
    risk["Profit"] / risk["Sales"] * 100
)

# Classify observed risk
def classify(row):
    if row["Profit_Margin_%"] < 0:
        return "LOSS"
    elif row["Profit_Margin_%"] < 5:
        return "HIGH RISK"
    elif row["Profit_Margin_%"] < 10:
        return "WATCH"
    else:
        return "HEALTHY"

risk["Risk_Level"] = risk.apply(classify, axis=1)

# Sort by sub-category and discount
risk = risk.sort_values(
    ["Sub-Category", "Discount"]
)

print("\n==============================")
print("DISCOUNT RISK MATRIX")
print("==============================")

print(
    risk.round(2).to_string(index=False)
)

# ============================================================
# Find first observed loss-making discount level
# ============================================================

loss_thresholds = []

for subcategory, group in risk.groupby("Sub-Category"):

    losses = group[group["Profit_Margin_%"] < 0]

    if len(losses) > 0:
        first_loss = losses.iloc[0]

        loss_thresholds.append({
            "Sub-Category": subcategory,
            "First_Observed_Loss_Discount":
                first_loss["Discount"],
            "Loss_Margin_%":
                first_loss["Profit_Margin_%"],
            "Loss_Rate_%":
                first_loss["Loss_Rate_%"]
        })

thresholds = pd.DataFrame(loss_thresholds)

print("\n==============================")
print("FIRST OBSERVED LOSS THRESHOLD")
print("==============================")

if len(thresholds) > 0:
    print(
        thresholds.round(2).to_string(index=False)
    )
else:
    print("No loss-making discount levels found.")

# ============================================================
# Highest-risk discount combinations
# ============================================================

high_risk = risk[
    risk["Profit_Margin_%"] < 0
].sort_values(
    "Profit_Margin_%"
)

print("\n==============================")
print("HIGHEST-RISK DISCOUNT COMBINATIONS")
print("==============================")

print(
    high_risk.head(20).round(2).to_string(index=False)
)

# ============================================================
# Save
# ============================================================

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

risk.to_csv(
    OUTPUT_DIR / "discount_risk_matrix.csv",
    index=False
)

thresholds.to_csv(
    OUTPUT_DIR / "discount_loss_thresholds.csv",
    index=False
)

print("\nReports saved:")
print(OUTPUT_DIR / "discount_risk_matrix.csv")
print(OUTPUT_DIR / "discount_loss_thresholds.csv")
