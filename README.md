Olist E-Commerce – Business & Operations Data Science

*** Executive Summary ***

This project investigates the operational drivers of customer dissatisfaction in an e-commerce platform, with a strong focus on delivery performance and its predictability.
Using the Brazilian E-Commerce Public Dataset by Olist, the analysis:
- Quantifies the operational impact of delivery delays
- Identifies regional and product-level risk patterns
- Evaluates whether negative customer experiences can be anticipated using order-level information

An interpretable machine learning model is developed as a decision-support tool.
The final analysis goes one step further by diagnosing the structural limits of predictability given the available data.


*** Business Problem ***

Customer dissatisfaction in e-commerce is often driven by operational issues such as delivery delays.
However, these drivers are rarely:
- Quantified rigorously
- Prioritized operationally
- Evaluated in terms of predictive feasibility

Core Questions
1. How strongly do delivery delays impact customer dissatisfaction?
2. Which regions and product categories represent structural operational risk?
3. Can negative customer experiences be reliably predicted using upstream order data?


*** Dataset ***

Brazilian E-Commerce Public Dataset by Olist (Kaggle)
The dataset covers the full e-commerce lifecycle:
- Orders lifecycle and timestamps
- Delivery performance
- Customer reviews and satisfaction
- Product, payment, and regional information

/!\ Important: The dataset does not contain operational logistics variables such as carrier-level reliability, warehouse backlog, or routing congestion.


*** Project Structure (3 Notebooks) ***

This project is structured as a progressive end-to-end analysis.

01_business_problem_and_data.ipynb
Purpose: Business framing and data understanding.

Content:
. Definition of the operational problem
. Construction of the target variable
. Data cleaning and merging
. Schema analysis
. Initial descriptive statistics
This notebook establishes the analytical foundation and clarifies operational stakes.

02_ops_analysis_and_insights.ipynb
Purpose: Business-oriented exploratory and operational analysis.

Key analyses:
Delivery Performance
- Late delivery rate
- Average and median delay
- Regional disparities
- Product category disparities
Customer Satisfaction
- Review score distribution
- Impact of delivery delays on review scores
- Identification of critical delay thresholds
Regional & Category Risk
- High-risk states
- Region × product category combinations
- Concentration of operational risk
This notebook translates raw data into operational insights and actionable business signals.

03_data_science_extension.ipynb
Purpose: Predictive modeling and structural diagnosis.

Objective
Predict negative customer experiences (review score ≤ 2).
Methodology
- Analytical dataset construction
- One-Hot Encoding of categorical variables
- Log transformation of skewed monetary features
- Feature scaling
- Train / test split
- Logistic Regression (class-balanced)
- Threshold optimization aligned with business objectives
Evaluation
- Precision–Recall analysis (preferred under class imbalance)
- Confusion matrix at optimized threshold
- Probability distribution analysis
- Coefficient interpretation
- SHAP analysis


*** Key Findings ***

1/ Operational Insight
-Delivery delays are the strongest observable driver of negative reviews
-Delays beyond a critical threshold sharply increase dissatisfaction
-Certain states and product categories consistently underperform
-A small subset of orders represents disproportionate operational risk

2/ Predictive Performance
Despite careful preprocessing and threshold optimization:
- Precision–Recall performance remains modest
- Strong overlap exists between predicted probabilities of positive and negative experiences
- No threshold achieves both strong recall and acceptable precision
This indicates weak class separability.

3/ Feature-Level Diagnosis
Coefficient inspection and SHAP analysis reveal:
- Moderate localized effects
- No dominant global predictor
- Most SHAP contributions centered around zero with small magnitude
The model captures fragmented micro-effects rather than structural drivers.


*** Core Insight ***

The limitation is not algorithmic. It is informational.

Negative customer experiences — particularly those driven by delivery delays — appear to depend heavily on downstream operational dynamics not present in the dataset, such as:
- Carrier-level variability
- Warehouse processing delays
- Logistics congestion
- Route-level inefficiencies
Order-level attributes alone are insufficient to reliably anticipate dissatisfaction.


*** Business & Operations Recommendations ***

From an operational perspective:
	Prioritize logistics improvements in structurally high-risk regions
	Monitor orders approaching critical delay thresholds
	Implement targeted SLAs for high-impact product categories
	Incorporate carrier and warehouse performance metrics into analytics pipelines

From a data strategy perspective:
	Enrich datasets with operational variables
	Integrate logistics performance KPIs
	Leverage real-time tracking signals


*** Limitations ***

Review data may be biased toward extreme experiences
Revenue impact approximated using payment values
Downstream operational factors are not observable
Predictive ceiling constrained by feature space limitations


*** Tech Stack ***

Python
pandas
numpy
scikit-learn
matplotlib
SHAP


*** Positioning ***

This project reflects the role of a Data Scientist embedded in business and operations teams, focusing on:
- Translating operational problems into analytical frameworks
- Delivering interpretable, decision-oriented insights
- Evaluating predictive feasibility rather than blindly optimizing metrics
- Diagnosing structural data limitations
It demonstrates the ability to move from business framing to modeling, and ultimately to strategic data recommendations.


*** Final Takeaway ***

Predictive modeling is not only about improving AUC.
It is about understanding whether the available data makes the problem solvable.
In this case, operational insight is strong — but predictive power is structurally constrained by missing logistics variables.
Recognizing that distinction is a key data science skill.