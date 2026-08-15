# Executive Summary

## Superstore Profitability Analysis

This project analyzes **10,194 retail transaction lines**, covering **5,111 unique orders** and **804 customers**, to understand the drivers of sales, profitability, discount risk, and loss-making transactions.

### Key KPIs

| KPI | Result |
|---|---:|
| Total Sales | $2,326,534.35 |
| Total Profit | $292,296.81 |
| Profit Margin | 12.56% |
| Unique Orders | 5,111 |
| Unique Customers | 804 |
| Loss-Making Lines | 1,901 |
| Loss-Line Share | 18.65% |

## Major Findings

### 1. Discount is negatively associated with profit

Pearson correlation:

**-0.2189**

Spearman correlation:

**-0.5415**

Statistical testing also found a significant difference between low- and high-discount transaction groups.

The relationship is not uniform across products, meaning discount policies should be differentiated by product economics.

### 2. Tables are a major profitability problem

Tables generated:

**-$17,753.21 total profit**

with a:

**-8.53% profit margin**

The sub-category became loss-making at a 20% observed discount level.

### 3. Furniture has weak overall profitability

Furniture generated:

**$754,747.76 sales**

but only:

**$19,730.00 profit**

for a:

**2.61% margin**

Technology and Office Supplies generated substantially stronger margins.

### 4. Loss-making transactions are significant

There are **1,901 loss-making transaction lines**, representing **18.65% of all lines**.

Together they generated approximately:

**-$157,038.93**

Reducing these losses represents an important profitability opportunity.

### 5. Profit is concentrated

The top 10 customers account for approximately:

**17.17% of total profit**

The top 10 products account for approximately:

**22.74% of total profit**

This suggests that some customers and products have disproportionate importance to overall profitability.

### 6. Multivariate modeling improves explanatory power

The baseline regression achieved:

**R² = 5.61%**

After adding:

- Quantity
- Category
- Sub-Category
- Region
- Segment

the model achieved:

**R² = 15.06%**

and reduced RMSE from:

**$225.88 → $214.51**

The multivariate discount coefficient was:

**-$331.62**

This indicates a negative association between discount and profit after controlling for the included variables.

## Business Recommendations

1. Avoid applying identical discount policies across all products.
2. Review high-discount Tables, Storage, Supplies, and other high-risk combinations.
3. Investigate recurring loss-making products and customers.
4. Protect high-profit customers and products.
5. Review Furniture pricing and discount strategy.
6. Use regional profitability when evaluating sales strategies.
7. Develop product-level discount thresholds using historical profitability.

## Important Caveat

This is observational data.

The statistical and regression results demonstrate **association**, not definitive causation.

The analysis therefore should not be interpreted as proof that a specific discount directly causes a specific amount of profit loss.

Additional cost, pricing, inventory, and experimental data would be required for causal analysis.

## Analytical Stack

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Git
- GitHub

## Project Workflow

```text
Data Quality
     ↓
Exploratory Analysis
     ↓
Visualization
     ↓
Risk Analysis
     ↓
Statistical Testing
     ↓
Regression Modeling
     ↓
Business Recommendations
