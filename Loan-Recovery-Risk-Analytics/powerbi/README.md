# Power BI Dashboard Guide

Import `../data/loan_recovery_data.csv` into Power BI.

Create these measures:
- Total Loans
- Total Outstanding
- Total Recovered
- Recovery Rate
- Default Rate
- High Risk Customers

Recommended visuals:
1. KPI cards: Total Loans, Outstanding, Recovered, Recovery Rate, Default Rate
2. Line chart: Loan_Date vs Recovered_Amount
3. Bar chart: City vs Recovery_Rate
4. Donut: Risk_Segment
5. Column chart: Collection_Agent vs Recovered_Amount
6. Scatter: Credit_Score vs Outstanding_Amount, legend by Risk_Segment
7. Table: Customer_ID, Days_Past_Due, Outstanding_Amount, Risk_Segment

Suggested slicers:
- Loan_Date
- City
- Loan_Type
- Risk_Segment
- Collection_Agent
