# Customer Churn Dashboard

## Project Overview

This project is an interactive data dashboard built using Streamlit to analyze customer churn behavior. The goal is to identify patterns and factors that contribute to customer churn using a real-world banking dataset.

The dashboard allows users to dynamically filter data and explore key business metrics such as churn rate, customer distribution, and behavioral patterns.

---

## Dataset Description

The dataset contains customer information from a bank, including:

- Customer demographics (Age, Gender, Geography)
- Account details (Balance, Number of Products)
- Activity indicators (IsActiveMember, HasCrCard)
- Target variable:
  - Exited (0 = Stayed, 1 = Churned)

---

## Features of the Dashboard

- Interactive filters (Gender, Geography)
- KPI metrics:
  - Total Customers
  - Churn Rate
  - Average Balance
  - Average Age
- Visualizations:
  - Churn distribution
  - Churn by Geography
  - Churn by Gender
  - Churn by Age (trend analysis)
  - Churn by Balance range
  - Churn by Number of Products
- Data export functionality:
  - Download filtered dataset as CSV

---

## Key Insights

- Customers in Germany show the highest churn rate compared to other regions.
- Female customers exhibit a slightly higher churn rate in this dataset.
- Churn tends to increase with age in certain segments.
- Customers with fewer products are more likely to churn.
- Certain balance ranges show higher churn concentration.

---

## Technologies Used

- Python
- Streamlit
- Pandas

---

## Project Structure
customer-churn-dashboard/
│
├── app.py
├── Churn_Modelling.csv
├── requirements.txt
└── README.md

---

## How to Run the Project

1. Install dependencies:
     pip install -r requirements.txt
   
2. Run the dashboard:
     streamlit run app.py
   
3. Open in browser:
     http://localhost:8501
   
---

## Deployment

The dashboard can be deployed using Streamlit Community Cloud for public access.

---

## Author

Data analysis project focused on customer churn and business insights.