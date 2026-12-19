# Retail Banking – Loan & Credit Risk Analysis

## Project Overview
This project analyzes retail banking data to understand loan distribution, customer credit scores, payment status, and loan defaults.

It uses SQL and Python to identify useful insights from customer and loan data.

## Technologies Used
- Python
- MySQL
- SQL
- Pandas
- Matplotlib

## Project Features
- Customer and loan data analysis
- Loan approval and rejection analysis
- Total and average loan amount calculation
- Credit score analysis
- Missed payment identification
- Loan default analysis
- Data visualization using charts

## Database Tables
1. Customers
2. Loans
3. Payments
4. Credit Scores
5. Income Details

## Project Structure
Retail_Banking_Aanalysis/
│
├── dataset/
├── sql/
├── python/
│   ├── db_connection.py
│   └── fetch_data.py
├── charts/
├── .gitignore
├── requirements.txt
└── README.md


## How to Run

1. Clone or download this repository.
2. Install the required libraries:

pip install -r requirements.txt

3. Create the MySQL database named `retail_banking`.
4. Create the required tables and import the dataset.
5. Create a `.env` file with your database credentials.
6. Run the Python analysis:

python python/fetch_data.py


## Key Insights
- Analyzed loan approval, rejection, and default status.
- Calculated total and average loan amounts.
- Identified customers with poor credit scores.
- Identified missed loan payments.
- Compared loan amounts across different loan types.

## Note
This project uses a small sample dataset for educational and analytical purposes.