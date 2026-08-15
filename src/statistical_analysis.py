import pandas as pd
from pathlib import Path
from scipy import stats

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "samplesuperstore.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "tables"

df = pd.read_csv(DATA_FILE)

# ============================================================
# 1. Pearson correlation
# ============================================================

r, p = stats.pearsonr(
    df["Discount"],
    df["Profit"]
)

print("\n==============================")
print("PEARSON CORRELATION")
print("==============================")

print(f"Correlation (r): {r:.4f}")
print(f"P-value:         {p:.10f}")

if p < 0.05:
    print("Result: statistically significant")
else:
    print("Result: not statistically significant")

# ============================================================
# 2. Spearman correlation
# ============================================================

rho, p_spearman = stats.spearmanr(
    df["Discount"],
    df["Profit"]
)

print("\n==============================")
print("SPEARMAN CORRELATION")
print("==============================")

print(f"Spearman rho: {rho:.4f}")
print(f"P-value:     {p_spearman:.10f}")

# ============================================================
# 3. Discount comparison
# ============================================================

low_discount = df[df["Discount"] <= 0.20]["Profit"]
high_discount = df[df["Discount"] > 0.20]["Profit"]

t_stat, p_ttest = stats.ttest_ind(
    low_discount,
    high_discount,
    equal_var=False
)

print("\n==============================")
print("LOW vs HIGH DISCOUNT")
print("==============================")

print(
    f"Low discount mean profit:  ${low_discount.mean():.2f}"
)

print(
    f"High discount mean profit: ${high_discount.mean():.2f}"
)

print(f"t-statistic: {t_stat:.4f}")
print(f"P-value:     {p_ttest:.10f}")

# ============================================================
# 4. Mann-Whitney U test
# ============================================================

u_stat, p_mann = stats.mannwhitneyu(
    low_discount,
    high_discount,
    alternative="two-sided"
)

print("\n==============================")
print("MANN-WHITNEY U TEST")
print("==============================")

print(f"U-statistic: {u_stat:.2f}")
print(f"P-value:     {p_mann:.10f}")

# ============================================================
# 5. Effect size
# ============================================================

pooled_std = (
    ((len(low_discount) - 1) * low_discount.var())
    + ((len(high_discount) - 1) * high_discount.var())
) / (
    len(low_discount) + len(high_discount) - 2
)

pooled_std = pooled_std ** 0.5

cohens_d = (
    low_discount.mean() - high_discount.mean()
) / pooled_std

print("\n==============================")
print("EFFECT SIZE")
print("==============================")

print(f"Cohen's d: {cohens_d:.4f}")

# ============================================================
# Save results
# ============================================================

results = pd.DataFrame({
    "Test": [
        "Pearson correlation",
        "Spearman correlation",
        "Welch t-test",
        "Mann-Whitney U",
        "Cohen's d"
    ],
    "Statistic": [
        r,
        rho,
        t_stat,
        u_stat,
        cohens_d
    ],
    "P_Value": [
        p,
        p_spearman,
        p_ttest,
        p_mann,
        None
    ]
})

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

results.to_csv(
    OUTPUT_DIR / "statistical_tests.csv",
    index=False
)

print("\nResults saved to:")
print(OUTPUT_DIR / "statistical_tests.csv")
