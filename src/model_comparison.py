import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TABLE_FILE = BASE_DIR / "outputs" / "tables" / "model_comparison.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "charts"

df = pd.read_csv(TABLE_FILE)

plt.figure(figsize=(8, 5))

plt.bar(
    df["Model"],
    df["R_squared"] * 100
)

plt.ylabel("R-squared (%)")
plt.title("Regression Model Comparison")
plt.tight_layout()

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

plt.savefig(
    OUTPUT_DIR / "model_comparison_r_squared.png",
    dpi=150
)

plt.close()

print("Model comparison chart saved.")
print(OUTPUT_DIR / "model_comparison_r_squared.png")
