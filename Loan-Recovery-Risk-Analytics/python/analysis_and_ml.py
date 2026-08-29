# Loan Recovery & Default Risk Analytics
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
import joblib

df = pd.read_csv("../data/loan_recovery_data.csv")
df["Loan_Date"] = pd.to_datetime(df["Loan_Date"])

# Basic checks
print(df.shape)
print(df.isna().sum())
print(df.describe(include="all"))

# Business KPIs
total_outstanding = df["Outstanding_Amount"].sum()
total_recovered = df["Recovered_Amount"].sum()
recovery_rate = total_recovered / total_outstanding
default_rate = df["Default_Flag"].mean()
print("Recovery rate:", round(recovery_rate*100,2), "%")
print("Default rate:", round(default_rate*100,2), "%")

# EDA
city_perf = df.groupby("City").agg(
    Loans=("Loan_ID","count"),
    Outstanding=("Outstanding_Amount","sum"),
    Recovered=("Recovered_Amount","sum"),
    Default_Rate=("Default_Flag","mean")
)
city_perf["Recovery_Rate"] = city_perf["Recovered"]/city_perf["Outstanding"]
print(city_perf.sort_values("Recovery_Rate", ascending=False))

risk_perf = df.groupby("Risk_Segment").agg(
    Customers=("Customer_ID","count"),
    Outstanding=("Outstanding_Amount","sum"),
    Recovered=("Recovered_Amount","sum"),
    Default_Rate=("Default_Flag","mean")
)
risk_perf["Recovery_Rate"] = risk_perf["Recovered"]/risk_perf["Outstanding"]
print(risk_perf)

# ML: predict default from information available before the outcome
features = [
    "Age","Monthly_Income","Loan_Amount","Tenure_Months","Credit_Score",
    "Payment_Delays","Missed_Payments","Contact_Success_Rate","Days_Past_Due",
    "City","Employment_Type","Loan_Type"
]
X = df[features]
y = df["Default_Flag"]

num_cols = ["Age","Monthly_Income","Loan_Amount","Tenure_Months","Credit_Score",
            "Payment_Delays","Missed_Payments","Contact_Success_Rate","Days_Past_Due"]
cat_cols = ["City","Employment_Type","Loan_Type"]

preprocess = ColumnTransformer([
    ("num", StandardScaler(), num_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols)
])

model = Pipeline([
    ("prep", preprocess),
    ("classifier", LogisticRegression(max_iter=2000, class_weight="balanced"))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=.2, random_state=42, stratify=y
)
model.fit(X_train, y_train)
pred = model.predict(X_test)
proba = model.predict_proba(X_test)[:,1]

print(classification_report(y_test, pred))
print("ROC-AUC:", round(roc_auc_score(y_test, proba), 3))
print("Confusion matrix:\n", confusion_matrix(y_test, pred))

joblib.dump(model, "../ml_model/default_risk_model.joblib")
print("Model saved to ml_model/default_risk_model.joblib")
