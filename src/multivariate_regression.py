import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "tables"

df = pd.read_csv(DATA_FILE)

# ============================================================
# Prepare variables
# ============================================================

numeric = df[["Discount", "Quantity"]].astype(float)

categorical = pd.get_dummies(
    df[["Category", "Sub-Category", "Region", "Segment"]],
    drop_first=True,
    dtype=float
)

X = pd.concat(
    [
        pd.Series(1.0, index=df.index, name="Intercept"),
        numeric,
        categorical
    ],
    axis=1
)

y = df["Profit"].astype(float)

X_matrix = X.to_numpy()
y_matrix = y.to_numpy()

# ============================================================
# OLS
# ============================================================

beta = np.linalg.lstsq(
    X_matrix,
    y_matrix,
    rcond=None
)[0]

predicted = X_matrix @ beta
residuals = y_matrix - predicted

n = len(y_matrix)
k = X_matrix.shape[1]

ss_res = np.sum(residuals ** 2)
ss_tot = np.sum((y_matrix - y_matrix.mean()) ** 2)

r_squared = 1 - ss_res / ss_tot

adjusted_r_squared = (
    1
    - (1 - r_squared) * (n - 1) / (n - k)
)

rmse = np.sqrt(
    ss_res / (n - k)
)

# ============================================================
# Coefficients
# ============================================================

coefficients = pd.DataFrame({
    "Variable": X.columns,
    "Coefficient": beta
})

coefficients["Abs_Coefficient"] = (
    coefficients["Coefficient"].abs()
)

coefficients = coefficients.sort_values(
    "Abs_Coefficient",
    ascending=False
)

# ============================================================
# Output
# ============================================================

print("\n==============================")
print("MULTIVARIATE PROFIT REGRESSION")
print("==============================")

print(
    "\nProfit = Discount + Quantity + "
    "Category + Sub-Category + Region + Segment"
)

print("\n==============================")
print("MODEL PERFORMANCE")
print("==============================")

print(f"Observations:       {n:,}")
print(f"Parameters:         {k}")
print(f"R-squared:          {r_squared:.4f}")
print(f"Adjusted R-squared: {adjusted_r_squared:.4f}")
print(f"RMSE:               ${rmse:.2f}")

print("\n==============================")
print("DISCOUNT EFFECT")
print("==============================")

discount_row = coefficients[
    coefficients["Variable"] == "Discount"
].iloc[0]

quantity_row = coefficients[
    coefficients["Variable"] == "Quantity"
].iloc[0]

print(
    f"Discount coefficient: "
    f"${discount_row['Coefficient']:,.4f}"
)

print(
    f"Quantity coefficient: "
    f"${quantity_row['Coefficient']:,.4f}"
)

print("\n==============================")
print("LARGEST MODEL COEFFICIENTS")
print("==============================")

print(
    coefficients.head(20)
    .round(4)
    .to_string(index=False)
)

# ============================================================
# Save
# ============================================================

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

coefficients.to_csv(
    OUTPUT_DIR / "multivariate_coefficients.csv",
    index=False
)

summary = pd.DataFrame({
    "Metric": [
        "Observations",
        "Parameters",
        "R_squared",
        "Adjusted_R_squared",
        "RMSE",
        "Discount_Coefficient",
        "Quantity_Coefficient"
    ],
    "Value": [
        n,
        k,
        r_squared,
        adjusted_r_squared,
        rmse,
        discount_row["Coefficient"],
        quantity_row["Coefficient"]
    ]
})

summary.to_csv(
    OUTPUT_DIR / "multivariate_summary.csv",
    index=False
)

print("\nReports saved.")
