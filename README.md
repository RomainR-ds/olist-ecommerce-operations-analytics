# Olist E-Commerce – Delivery Delay & Customer Satisfaction Analysis

![Project Preview](outputs/01_Delivery_Delay_vs_Customer_Review_Score.png)

![Dataset](https://img.shields.io/badge/Dataset-Olist%20Brazilian%20Ecommerce-blue)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)

---

# Project Overview

This project analyzes operational drivers of customer dissatisfaction in an e-commerce platform using the Brazilian E-Commerce Public Dataset by Olist.

The analysis focuses on one key operational question:

**To what extent are negative customer experiences driven by delivery delays, and can they be predicted using information available at order time?**

The project combines business analysis, exploratory data analysis, and predictive modeling to evaluate both the **operational impact** and the **predictive feasibility** of anticipating negative customer experiences.

The final conclusion highlights an important data science insight:

**the main limitation is not algorithmic performance, but missing operational information in the dataset.**

---

# Key Results

- Delivery delays are strongly associated with low customer review scores  
- Several Brazilian states exhibit structurally higher late-delivery rates  
- Certain product categories show persistent logistics risk  
- A predictive model built using order-time information shows limited predictive performance  
- The primary limitation is informational: key logistics variables are missing from the dataset  

---

# Repository Highlights

- Business-oriented operational analysis of delivery performance  
- Identification of regional and product-category logistics risk  
- Interpretable machine learning model for predicting negative customer experiences  
- Business-oriented threshold optimization  
- Diagnostic of predictive limitations due to missing operational data  

---

# Business Problem

Customer dissatisfaction in e-commerce is frequently linked to operational failures, particularly **late deliveries**.

However, these operational drivers are rarely:

- quantified rigorously  
- analyzed across regions and product categories  
- evaluated in terms of predictive feasibility  

This project investigates three key questions:

1. **How strongly do delivery delays impact customer satisfaction?**  
2. **Which regions and product categories show structural operational risk?**  
3. **Can negative customer experiences be predicted using only upstream order data?**

---

# Dataset

Source: Brazilian E-Commerce Public Dataset by Olist (Kaggle)

The dataset captures the full lifecycle of e-commerce orders:

- order lifecycle and timestamps  
- delivery performance  
- customer reviews and satisfaction  
- product categories  
- payments and order values  
- geographic information  

⚠️ Important limitation:

The dataset **does not include operational logistics variables**, such as:

- carrier-level reliability  
- warehouse backlog  
- routing congestion  
- real-time shipment tracking  

This limitation plays a central role in the final conclusions.

---

# Visual Insights

## Delivery Delay vs Customer Satisfaction

![Delivery Delay vs Review Score](outputs/01_Delivery_Delay_vs_Customer_Review_Score.png)

Delivery delays show a strong relationship with customer dissatisfaction.  
Orders arriving late are significantly more likely to receive lower review scores, highlighting the operational importance of delivery reliability.

---

## Regional Delivery Risk

![Late Delivery by State](outputs/02_States_with_Highest_Share_of_Late_Deliveries.png)

Delivery reliability varies significantly across Brazilian states.  
Some regions exhibit structurally higher rates of late deliveries, suggesting persistent logistical challenges.

---

## Product Category Risk

![Late Delivery by Category](outputs/03_Product_Categories_with_Highest_Share_of_Late_Deliveries.png)

Certain product categories are consistently more exposed to delivery delays, potentially due to supply chain complexity or shipping constraints.

---

## Business Cost vs Decision Threshold

![Business Cost vs Threshold](outputs/04_Business_Cost_vs_Decision_Threshold.png)

Instead of optimizing standard metrics like accuracy, the model threshold is selected by minimizing **expected business cost**.  
This reflects a practical data science approach focused on operational decision-making.

---

## Probability Distribution Analysis

![Probability Distribution](outputs/05_Probability_Distribution.png)

Predicted probability distributions for satisfied and dissatisfied customers show **significant overlap**, indicating weak class separability.

This suggests that the available order-level features contain limited predictive signal.

---

# Predictive Modeling

The project extends the operational analysis with a predictive modeling exercise.

**Objective**

Predict negative customer experiences defined as:
```
review_score ≤ 2
```
using only information available **at order time**.

---

## Modeling Pipeline

- analytical dataset construction  
- feature engineering  
- one-hot encoding for categorical variables  
- log transformation of skewed monetary variables  
- feature scaling  
- train/test split  
- logistic regression (class-balanced)  
- threshold optimization aligned with business cost  

Evaluation focuses on **Precision–Recall**, which is more appropriate under class imbalance.

---

# Core Insight

The primary limitation of the predictive model is **informational rather than algorithmic**.

Negative customer experiences — particularly those driven by delivery delays — appear to depend heavily on **downstream operational dynamics** not present in the dataset, including:

- carrier performance variability  
- warehouse processing delays  
- logistics congestion  
- route-level inefficiencies  

As a result, **order-level attributes alone are insufficient to reliably anticipate dissatisfaction**.

---

# Business Recommendations

### Operational Strategy

- prioritize logistics improvements in structurally high-risk regions  
- monitor orders approaching critical delay thresholds  
- implement targeted SLAs for high-risk product categories  

### Data Strategy

To unlock stronger predictive capabilities, organizations should enrich datasets with:

- carrier performance metrics  
- warehouse processing KPIs  
- logistics routing data  
- real-time shipment tracking signals  

---

# Project Structure

```
project-root
│
├── notebooks
│ ├── 01_business_problem_and_data.ipynb
│ ├── 02_ops_analysis_and_insights.ipynb
│ └── 03_data_science_extension.ipynb
│
├── scripts
│ └── helper scripts used for data preparation and analysis
│
├── sql
│ └── SQL queries used for data exploration and dataset preparation
│
├── outputs
│ ├── 01_Delivery_Delay_vs_Customer_Review_Score.png
│ ├── 02_States_with_Highest_Share_of_Late_Deliveries.png
│ ├── 03_Product_Categories_with_Highest_Share_of_Late_Deliveries.png
│ ├── 04_Business_Cost_vs_Decision_Threshold.png
│ └── 05_Probability_Distribution.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Tech Stack

Python  
pandas  
numpy  
scikit-learn  
matplotlib  
SHAP  

---

# Positioning

This project illustrates the role of a **Data Scientist embedded in business and operations teams**, focusing on:

- translating operational problems into analytical frameworks  
- extracting decision-oriented insights from complex data  
- building interpretable predictive models  
- diagnosing structural limitations in available data  

---

# Final Takeaway

Predictive modeling is not only about improving metrics.

A key data science skill is determining **whether the available data actually makes the problem solvable**.

In this case:

- operational insights are strong  
- predictive power remains limited due to missing logistics variables  

Recognizing this distinction is essential for building **useful, decision-oriented data science solutions**.

