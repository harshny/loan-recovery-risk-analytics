-- Loan Recovery & Default Risk Analytics
-- SQLite/PostgreSQL-friendly analytical queries

-- 1. Portfolio KPIs
SELECT
    COUNT(DISTINCT Loan_ID) AS total_loans,
    SUM(Outstanding_Amount) AS total_outstanding,
    SUM(Recovered_Amount) AS total_recovered,
    ROUND(100.0 * SUM(Recovered_Amount) / NULLIF(SUM(Outstanding_Amount),0),2) AS recovery_rate_pct,
    ROUND(100.0 * AVG(Default_Flag),2) AS default_rate_pct
FROM loan_recovery_data;

-- 2. City-wise performance
SELECT City,
       COUNT(*) AS loans,
       SUM(Outstanding_Amount) AS outstanding,
       SUM(Recovered_Amount) AS recovered,
       ROUND(100.0*SUM(Recovered_Amount)/NULLIF(SUM(Outstanding_Amount),0),2) AS recovery_rate_pct,
       ROUND(100.0*AVG(Default_Flag),2) AS default_rate_pct
FROM loan_recovery_data
GROUP BY City
ORDER BY recovery_rate_pct DESC;

-- 3. Risk segment analysis
SELECT Risk_Segment,
       COUNT(*) AS customers,
       SUM(Outstanding_Amount) AS outstanding,
       SUM(Recovered_Amount) AS recovered,
       ROUND(100.0*AVG(Default_Flag),2) AS default_rate_pct
FROM loan_recovery_data
GROUP BY Risk_Segment
ORDER BY default_rate_pct DESC;

-- 4. Agent performance
SELECT Collection_Agent,
       COUNT(*) AS assigned_loans,
       SUM(Recovered_Amount) AS recovered,
       ROUND(100.0*SUM(Recovered_Amount)/NULLIF(SUM(Outstanding_Amount),0),2) AS recovery_rate_pct
FROM loan_recovery_data
GROUP BY Collection_Agent
ORDER BY recovery_rate_pct DESC;

-- 5. High-risk customers requiring priority
SELECT Customer_ID, Loan_ID, City, Credit_Score, Missed_Payments,
       Days_Past_Due, Outstanding_Amount, Risk_Segment
FROM loan_recovery_data
WHERE Risk_Segment = 'High Risk'
ORDER BY Outstanding_Amount DESC
LIMIT 25;

-- 6. Monthly recovery trend
SELECT strftime('%Y-%m', Loan_Date) AS loan_month,
       SUM(Outstanding_Amount) AS outstanding,
       SUM(Recovered_Amount) AS recovered,
       ROUND(100.0*SUM(Recovered_Amount)/NULLIF(SUM(Outstanding_Amount),0),2) AS recovery_rate_pct
FROM loan_recovery_data
GROUP BY strftime('%Y-%m', Loan_Date)
ORDER BY loan_month;
