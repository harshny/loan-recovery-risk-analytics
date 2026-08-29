# AI-Powered Loan Recovery & Default Risk Analytics

## Project Overview
An end-to-end Data Analytics + Machine Learning project designed to analyze loan collections, identify recovery patterns, segment customers by risk, and predict default risk.

> **Dataset note:** This project uses a synthetically generated dataset for portfolio/educational purposes. It is not affiliated with or based on confidential data from CredResolve or any other company.

## Business Problem
Collection teams need to prioritize accounts, understand recovery performance, and identify customers with elevated default risk. This project combines SQL, Python, Machine Learning, and Power BI to turn loan-level data into actionable insights.

## Objectives
- Measure portfolio outstanding and recovery performance
- Analyze recovery and default rates by city, loan type, risk segment, and collection agent
- Identify high-risk accounts for collection prioritization
- Build a machine-learning model to predict default risk
- Provide an executive Power BI dashboard

## Tech Stack
**Python:** Pandas, NumPy, Matplotlib, Scikit-learn, Joblib  
**SQL:** Aggregations, GROUP BY, CASE/filtering, business KPIs  
**Power BI:** Data modeling, DAX measures, interactive dashboard  
**Excel:** Initial data inspection and validation  
**GitHub:** Version control and project documentation

## Project Structure
```text
Loan-Recovery-Risk-Analytics/
├── data/
│   └── loan_recovery_data.csv
├── sql/
│   └── analysis_queries.sql
├── python/
│   └── analysis_and_ml.py
├── ml_model/
│   └── default_risk_model.joblib
├── powerbi/
│   └── README.md
└── README.md
```

## Key KPIs
- Total Loans
- Total Outstanding Amount
- Total Recovered Amount
- Recovery Rate
- Default Rate
- High-Risk Customer Count
- Average Days Past Due

## Machine Learning
A Logistic Regression classification pipeline is used to predict the `Default_Flag`.

### Features
Credit score, income, loan amount, tenure, payment delays, missed payments, contact success rate, days past due, city, employment type, and loan type.

### Evaluation
The model is evaluated using:
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC

## Power BI Dashboard
The recommended dashboard has 3 pages:

### 1. Executive Overview
Cards for total loans, outstanding, recovered, recovery rate, default rate.
Charts for monthly recovery trend and city performance.

### 2. Risk & Collections
Risk-segment distribution, default rate by segment, days-past-due analysis, high-risk customer table.

### 3. Agent & Regional Performance
Agent recovery leaderboard, city-wise recovery, loan-type performance, interactive slicers.

## Important DAX Measures
```DAX
Total Loans = DISTINCTCOUNT(LoanRecovery[Loan_ID])

Total Outstanding = SUM(LoanRecovery[Outstanding_Amount])

Total Recovered = SUM(LoanRecovery[Recovered_Amount])

Recovery Rate =
DIVIDE([Total Recovered], [Total Outstanding], 0)

Default Rate =
DIVIDE(
    CALCULATE(COUNTROWS(LoanRecovery), LoanRecovery[Default_Flag] = 1),
    COUNTROWS(LoanRecovery),
    0
)

High Risk Customers =
CALCULATE(
    DISTINCTCOUNT(LoanRecovery[Customer_ID]),
    LoanRecovery[Risk_Segment] = "High Risk"
)
```

## Example Business Questions
1. Which cities have the strongest recovery rates?
2. Which risk segment contributes the highest default exposure?
3. Which collection agents recover the most outstanding amount?
4. Which accounts should collection teams prioritize?
5. What customer/loan characteristics are associated with higher default risk?

## Disclaimer
This is an independent portfolio project using synthetic data. It is intended to demonstrate analytical and machine-learning skills and does not represent the systems, data, or internal processes of any company.
