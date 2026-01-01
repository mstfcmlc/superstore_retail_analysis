# Superstore Sales & Profitability Analysis

## Project Overview
This project conducts an exploratory data analysis (EDA) on the Superstore dataset to uncover the key drivers of profitability, with a specific focus on discounting behavior and its impact across product categories and customer segments.

The analysis is designed to support data-driven pricing and discount strategy decisions rather than purely descriptive reporting.

---

## Business Objectives
- Analyze the relationship between sales, discounts, and profitability  
- Identify discount thresholds that systematically erode margins  
- Detect loss-making categories and customer segments  
- Provide actionable insights to support pricing and discount governance  

---

## Dataset
The analysis uses the publicly available **Superstore dataset**, which includes:
- Order-level transactional data  
- Customer and segment information  
- Product categories and sub-categories  
- Sales, discount, and profit metrics  

---

## Analytical Approach
- Data cleaning and standardization using reusable utility functions  
- Exploratory analysis of numeric and categorical variables  
- Discount-level binning to capture non-linear profit behavior  
- Category and segment-level profitability breakdowns  
- Visualization-driven insight generation with reproducible plots  

All core logic and plotting functions are modularized in `utils.py`, ensuring reusability and reproducibility.

---

## Key Insights

### 1. Discounting Has a Non-Linear Impact on Profitability
Profitability declines sharply beyond moderate discount levels. While low discounts are often absorbed by existing margin structures, aggressive discounting consistently shifts profit distributions into negative territory, indicating structural margin erosion rather than isolated outliers.

---

### 2. Discount Sensitivity Varies Significantly by Product Category
Product categories respond differently to discounting:
- **Furniture** shows the highest sensitivity, with profits turning negative even at mid-level discounts.
- **Office Supplies** demonstrate greater resilience, maintaining relatively stable profit distributions under comparable discount levels.

This highlights the risk of uniform discount policies across heterogeneous product portfolios.

---

### 3. Uniform Discount Policies Mask Category-Specific Risks
Applying a single discount framework across all categories conceals significant differences in margin dynamics. Category-specific discount thresholds would materially reduce downside risk and prevent structurally unprofitable sales behavior.

---

### 4. Operational Implication: Discounting as a Controlled Pricing Lever
Discounts should be treated as a controlled pricing lever rather than a volume-driven incentive. The findings support the implementation of differentiated discount caps by category to protect overall profitability without sacrificing strategic sales flexibility.


---

## Tools & Technologies
- Python  
- Pandas, NumPy  
- Matplotlib, Seaborn  
- Jupyter Notebook  