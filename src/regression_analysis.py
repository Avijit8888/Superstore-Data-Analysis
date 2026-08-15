import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "tables"

df = pd.read_csv(DATA_FILE)

# ------------------------------------------------------------
# Prepare variables
# ------------------------------------------------------------

# Convert categorical Category into dummy variables
category_dummies = pd.get_dummies(
    df["Category"],
    prefix="Category",
    drop_first=True,
    dtype=float
)

# Predictor matrix:
# Intercept + Discount + Category controls
X = pd.concat(
    [
        pd.Series(1.0, index=df.index, name="Intercept"),
        df[["Discount"]].astype(float),
        category_dummies
    ],
    axis=1
)

y = df["Profit"].astype(float)

# ------------------------------------------------------------
# Ordinary Least Squares
# ------------------------------------------------------------

X_matrix = X.to_numpy()
y_matrix = y.to_numpy()

beta = np.linalg.lstsq(
    X_matrix,
    y_matrix,
    rcond=None
)[0]

predicted = X_matrix @ beta
residuals = y_matrix - predicted

# ------------------------------------------------------------
# Model statistics
# ------------------------------------------------------------

n = len(y_matrix)
k = X_matrix.shape[1]

ss_res = np.sum(residuals ** 2)
ss_tot = np.sum((y_matrix - y_matrix.mean()) ** 2)

r_squared = 1 - (ss_res / ss_tot)

adjusted_r_squared = (
    1
    - (1 - r_squared) * (n - 1) / (n - k)
)

mse = ss_res / (n - k)
rmse = np.sqrt(mse)

# ------------------------------------------------------------
# Coefficient table
# ------------------------------------------------------------

coefficients = pd.DataFrame({
    "Variable": X.columns,
    "Coefficient": beta
})

# ------------------------------------------------------------
# Results
# ------------------------------------------------------------

print("\n==============================")
print("PROFIT REGRESSION")
print("==============================")

print("\nModel:")
print("Profit = Intercept + Discount + Category controls")

print("\nCoefficients:")

print(
    coefficients.round(4).to_string(index=False)
)

print("\n==============================")
print("MODEL PERFORMANCE")
print("==============================")

print(f"Observations:       {n:,}")
print(f"Parameters:         {k}")
print(f"R-squared:          {r_squared:.4f}")
print(f"Adjusted R-squared: {adjusted_r_squared:.4f}")
print(f"RMSE:               ${rmse:.2f}")

discount_coefficient = coefficients.loc[
    coefficients["Variable"] == "Discount",
    "Coefficient"
].iloc[0]

print("\n==============================")
print("DISCOUNT EFFECT")
print("==============================")

print(
    f"Estimated profit change per +1.00 discount: "
    f"${discount_coefficient:,.2f}"
)

print(
    f"Estimated profit change per +10 percentage points: "
    f"${discount_coefficient * 0.10:,.2f}"
)

print(
    f"Estimated profit change per +20 percentage points: "
    f"${discount_coefficient * 0.20:,.2f}"
)

# ------------------------------------------------------------
# Save results
# ------------------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

coefficients.to_csv(
    OUTPUT_DIR / "regression_coefficients.csv",
    index=False
)

model_summary = pd.DataFrame({
    "Metric": [
        "Observations",
        "Parameters",
        "R_squared",
        "Adjusted_R_squared",
        "RMSE",
        "Discount_Coefficient"
    ],
    "Value": [
        n,
        k,
        r_squared,
        adjusted_r_squared,
        rmse,
        discount_coefficient
    ]
})

model_summary.to_csv(
    OUTPUT_DIR / "regression_summary.csv",
    index=False
)

print("\nReports saved:")
print(OUTPUT_DIR / "regression_coefficients.csv")
print(OUTPUT_DIR / "regression_summary.csv")
