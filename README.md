# Superstore Data Analysis

A reproducible exploratory data analysis (EDA) project using the Superstore retail sales dataset.

## Project Objective

The goal of this project is to understand:

- Sales performance
- Profitability
- Discount impact
- Category and sub-category performance
- Customer and order patterns
- Monthly and yearly trends
- Profit margins

## Dataset

The dataset contains 10,194 transaction lines and 21 columns.

Key fields include:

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

Date range:

**January 3, 2023 – December 30, 2026**

Note: the dataset contains future-dated 2026 records relative to the analysis date. Therefore, 2026 is treated as a complete dataset year rather than real-world year-to-date performance.

## Overall KPIs

| Metric | Value |
|---|---:|
| Total Sales | $2,326,534.35 |
| Total Profit | $292,296.81 |
| Total Quantity | 38,654 |
| Unique Orders | 5,111 |
| Unique Customers | 804 |
| Profit Margin | 12.56% |

## Key Findings

### 1. Discount and Profit

The correlation between discount and profit is:

**-0.2189**

This indicates a negative relationship between discount level and profit.

The relationship between discount and sales is much weaker:

**-0.0278**

### 2. Discount Threshold

The analysis shows a major profitability change around higher discount levels.

At 20% discount:

**+$91,079.95 profit**

At 30% discount:

**-$10,513.45 profit**

This suggests that aggressive discounting is associated with substantially weaker profitability.

### 3. Weakest Sub-Categories

| Sub-Category | Profit Margin |
|---|---:|
| Tables | -8.53% |
| Bookcases | -3.15% |
| Supplies | -2.51% |

Tables are the largest profitability problem:

**$208,020.18 sales → -$17,753.21 profit**

### 4. Strongest Sub-Categories by Margin

| Sub-Category | Profit Margin |
|---|---:|
| Labels | 43.90% |
| Paper | 43.39% |
| Envelopes | 42.28% |
| Copiers | 37.21% |

### 5. Category Performance

| Category | Sales | Profit | Margin |
|---|---:|---:|---:|
| Furniture | $754,747.76 | $19,730.00 | 2.61% |
| Office Supplies | $731,893.31 | $126,023.44 | 17.22% |
| Technology | $839,893.28 | $146,543.38 | 17.45% |

Furniture generates substantial revenue but comparatively weak profitability.

## Methodology

The analysis follows this workflow:

1. Load raw CSV data
2. Inspect dataset structure
3. Validate missing values
4. Check duplicate records
5. Convert date fields
6. Calculate overall KPIs
7. Analyze discount levels
8. Analyze categories
9. Analyze sub-categories
10. Calculate profit margins
11. Analyze monthly trends
12. Analyze yearly trends
13. Calculate correlations
14. Generate visualizations

## Project Structure

```text
Superstore-Data-Analysis/
│
├── data/
│   └── samplesuperstore.csv
│
├── src/
│   ├── analysis.py
│   └── visualize.py
│
├── outputs/
│   ├── tables/
│   └── charts/
│
├── README.md
├── requirements.txt
└── .gitignore
