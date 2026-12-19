import pandas as pd
import matplotlib.pyplot as plt
from db_connection import get_connection

# Connect to MySQL
mydb = get_connection()

# Fetch data
customers = pd.read_sql("SELECT * FROM customers", mydb)
loans = pd.read_sql("SELECT * FROM loans", mydb)
payments = pd.read_sql("SELECT * FROM payments", mydb)
credit_scores = pd.read_sql("SELECT * FROM credit_scores", mydb)
income = pd.read_sql("SELECT * FROM income_details", mydb)

# Total Loans
print("\nTOTAL NUMBER OF LOANS:")
print(len(loans))

# Loan Status
print("\nLOAN STATUS COUNT:")
print(loans["loan_status"].value_counts())

# Loan Amount
print("\nTOTAL LOAN AMOUNT:")
print(loans["loan_amount"].sum())

print("\nAVERAGE LOAN AMOUNT:")
print(loans["loan_amount"].mean())

# Loan Amount by Type
print("\nLOAN AMOUNT BY TYPE:")
print(loans.groupby("loan_type")["loan_amount"].sum())

# Defaulted Loans
defaulted_loans = loans[loans["loan_status"] == "Defaulted"]

print("\nDEFAULTED LOANS:")
print(defaulted_loans)

print("\nTOTAL DEFAULTED AMOUNT:")
print(defaulted_loans["loan_amount"].sum())

# Poor Credit Scores
poor_credit = credit_scores[credit_scores["credit_category"] == "Poor"]

print("\nPOOR CREDIT CUSTOMERS:")
print(poor_credit)

# Missed Payments
missed_payments = payments[payments["payment_status"] == "Missed"]

print("\nMISSED PAYMENTS:")
print(missed_payments)

# High Income Customers
high_income = income[income["monthly_income"] > 50000]

print("\nHIGH INCOME CUSTOMERS:")
print(high_income)

# Average Credit Score
print("\nAVERAGE CREDIT SCORE:")
print(credit_scores["credit_score"].mean())

# Combine Loans and Credit Scores
loan_risk = pd.merge(loans, credit_scores, on="customer_id")

print("\nLOAN AND CREDIT SCORE DETAILS:")
print(loan_risk[["customer_id", "loan_status", "credit_score", "credit_category"]])

# Defaulted Customer Analysis
defaulted_customers = loan_risk[loan_risk["loan_status"] == "Defaulted"]

print("\nDEFAULTED CUSTOMERS:")
print(defaulted_customers[["customer_id", "credit_score", "credit_category", "loan_amount"]])

# Final Project Summary
print("\n----- RETAIL BANKING ANALYSIS SUMMARY -----")

print("Total Customers:", len(customers))
print("Total Loans:", len(loans))
print("Approved Loans:", len(loans[loans["loan_status"] == "Approved"]))
print("Defaulted Loans:", len(defaulted_loans))
print("Rejected Loans:", len(loans[loans["loan_status"] == "Rejected"]))
print("Total Loan Amount:", loans["loan_amount"].sum())
print("Defaulted Loan Amount:", defaulted_loans["loan_amount"].sum())
print("Poor Credit Customers:", len(poor_credit))
print("Missed Payments:", len(missed_payments))


# Loan Status Chart
loans["loan_status"].value_counts().plot(kind="bar")

plt.title("Loan Status Analysis")
plt.xlabel("Loan Status")
plt.ylabel("Number of Loans")
plt.tight_layout()
plt.show()

# Loan Type Chart
loans.groupby("loan_type")["loan_amount"].sum().plot(kind="bar")

plt.title("Loan Amount by Type")
plt.xlabel("Loan Type")
plt.ylabel("Loan Amount")
plt.tight_layout()
plt.show()

# Credit Score Chart
credit_scores["credit_category"].value_counts().plot(kind="bar")

plt.title("Credit Score Analysis")
plt.xlabel("Credit Category")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()
# Close connection
mydb.close()
