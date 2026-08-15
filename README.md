# Superstore Data Analysis

A comprehensive exploratory, statistical, risk, and regression analysis of the Superstore retail dataset using Python.

## Project Overview

This project analyzes 10,194 transaction lines from a retail Superstore dataset to identify:

- Sales and profit trends
- Product and category profitability
- Customer profitability
- Regional performance
- Discount-related risks
- Loss-making products and customers
- Statistical relationships between discount and profit
- Factors associated with transaction-level profitability

The project progresses from basic data quality analysis to statistical testing and multivariate regression.

---

## Dataset

**Rows:** 10,194  
**Columns:** 21  
**Unique Orders:** 5,111  
**Unique Customers:** 804  

### Main Variables

- Order Date
- Ship Date
- Customer
- Segment
- Region
- Category
- Sub-Category
- Product
- Sales
- Quantity
- Discount
- Profit

---

# Key Business Findings

## Overall Performance

| KPI | Value |
|---|---:|
| Total Sales | $2,326,534.35 |
| Total Profit | $292,296.81 |
| Total Quantity | 38,654 |
| Unique Orders | 5,111 |
| Unique Customers | 804 |
| Profit Margin | 12.56% |

---

## Category Performance

Technology generated the highest total profit:

| Category | Sales | Profit | Margin |
|---|---:|---:|---:|
| Furniture | $754,747.76 | $19,730.00 | 2.61% |
| Office Supplies | $731,893.31 | $126,023.44 | 17.22% |
| Technology | $839,893.28 | $146,543.38 | 17.45% |

Furniture is the major profitability concern despite substantial sales volume.

---

## Sub-Category Risk

The weakest sub-categories by total profit were:

- Tables: **-$17,753**
- Bookcases: **-$3,632**
- Supplies: **-$1,171**

Tables had a negative profit margin of approximately **-8.53%**.

---

## Discount Risk

Discount and profit showed a negative relationship.

### Correlation

**Pearson correlation:** -0.2189

**Spearman correlation:** -0.5415

Higher discount levels are associated with lower profitability.

However, the effect is highly dependent on the product/sub-category.

For example, Tables showed:

| Discount | Profit Margin |
|---:|---:|
| 0% | 18.60% |
| 20% | -0.65% |
| 30% | -13.49% |
| 40% | -35.49% |
| 50% | -63.00% |

This demonstrates why a single company-wide discount threshold may be inappropriate.

---

# Statistical Validation

Several statistical tests were performed.

### Welch t-test

Low-discount transactions had an average profit of approximately:

**$48.79**

High-discount transactions had an average profit of approximately:

**-$96.13**

The difference was statistically significant.

### Mann–Whitney U Test

The profit distributions between the two discount groups were statistically different.

### Effect Size

**Cohen's d = 0.6384**

This represents a moderate effect size.

These results support the conclusion that discount levels are meaningfully associated with profitability in this dataset.

---

# Regression Analysis

Two regression models were developed.

## Model 1 — Baseline

Variables:

- Discount
- Category

Results:

| Metric | Result |
|---|---:|
| R² | 5.61% |
| Adjusted R² | 5.58% |
| RMSE | $225.88 |

Discount coefficient:

**-$240.68**

---

## Model 2 — Multivariate

Variables:

- Discount
- Quantity
- Category
- Sub-Category
- Region
- Segment

Results:

| Metric | Result |
|---|---:|
| R² | 15.06% |
| Adjusted R² | 14.85% |
| RMSE | $214.51 |

Discount coefficient:

**-$331.62**

Quantity coefficient:

**+$7.24**

The expanded model improved explanatory power substantially compared with the baseline model.

However, the R² of 15.06% also shows that many factors influencing transaction-level profit are not captured by this model.

---

# Profit Concentration

The top 10 customers generated approximately:

**17.17% of total profit**

The top 10 products generated approximately:

**22.74% of total profit**

This indicates meaningful concentration of profitability.

---

# Loss Analysis

The dataset contains:

**1,901 loss-making transaction lines**

representing:

**18.65% of all lines**

These loss-making lines generated approximately:

**-$157,038.93**

This makes loss prevention a major opportunity for profitability improvement.

---

# Regional Performance

| Region | Sales | Profit | Margin |
|---|---:|---:|---:|
| Central | $503,170.67 | $39,865.31 | 7.92% |
| East | $691,828.17 | $94,883.26 | 13.71% |
| South | $391,721.90 | $46,749.43 | 11.93% |
| West | $739,813.61 | $110,798.82 | 14.98% |

West produced the highest total profit and profit margin.

Central showed the weakest profitability among the four regions.

---

# Customer Analysis

Top customers by profit included:

- Tamara Chand
- Raymond Buch
- Sanjit Chand
- Hunter Lopez
- Adrian Barton

Customer-level profitability was analyzed using:

- Orders
- Sales
- Profit
- Profit margin

Loss-making customers were also identified for risk analysis.

---

# Visualizations

The project includes:

- Monthly sales and profit
- Profit by sub-category
- Discount vs profit
- Category profit margin
- Regression model comparison

Charts are available in:

`outputs/charts/`

---

# Project Structure

```text
Superstore-Data-Analysis/
│
├── data/
│   └── samplesuperstore.csv
│
├── outputs/
│   ├── charts/
│   └── tables/
│
├── src/
│   ├── analysis.py
│   ├── visualize.py
│   ├── deep_analysis.py
│   ├── risk_analysis.py
│   ├── loss_analysis.py
│   ├── discount_risk.py
│   ├── statistical_analysis.py
│   ├── regression_analysis.py
│   ├── multivariate_regression.py
│   └── model_comparison.py
│
├── requirements.txt
├── README.md
└── .gitignore
