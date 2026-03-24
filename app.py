import streamlit as st
import pandas as pd

df = pd.read_csv("Churn_Modelling.csv")

st.markdown("""This dashboard analyzes customer churn for a bank. Use the filters on the left to explore different segments of customers and understand their churn behavior.""")

st.title("Customer Churn Prediction")

st.write("Dataset Overview")
st.write(df.head())

st.sidebar.header("Filters")

selected_gender = st.sidebar.selectbox("Select Gender", df["Gender"].unique())
selected_geo = st.sidebar.selectbox("Select Geography", df["Geography"].unique())

filtered_df = df[
    (df["Gender"] == selected_gender) & 
    (df["Geography"] == selected_geo)
]

st.divider()

st.markdown('### 📊 Key Metrics')

total_customers = filtered_df.shape[0]
churn_rate = filtered_df["Exited"].mean()
col1, col2 = st.columns(2)

col1.metric(f"Total Customers", total_customers)
col2.metric(f"Churn Rate", f"{churn_rate:.2f}")

avg_balance = filtered_df["Balance"].mean()
avg_age = filtered_df["Age"].mean()

col3, col4 = st.columns(2)
col3.metric(f"Average Balance", f"{avg_balance:.2f}")
col4.metric(f"Average Age", f"{avg_age:.2f}")

st.divider()

st.subheader("Churn Distribution")
st.bar_chart(filtered_df["Exited"].value_counts())

st.divider()

st.markdown('### 📍 Churn Analysis by Geography')
churn_by_geo = filtered_df.groupby("Geography")["Exited"].mean()
st.bar_chart(churn_by_geo)

st.divider()

st.markdown('### 👤 Churn Analysis by Gender')
churn_by_gender = filtered_df.groupby("Gender")["Exited"].mean()
st.bar_chart(churn_by_gender)

st.divider()

st.markdown('### 🎯 Churn by Age')
age_churn = filtered_df.groupby("Age")["Exited"].mean()
st.line_chart(age_churn)

st.divider()

st.markdown('### 💰 Churn by Balance')
balance_churn = filtered_df.groupby("Balance")["Exited"].mean()
st.line_chart(balance_churn)

st.divider()

st.markdown('### 🛍️ Churn by Number of profucts')
product_churn = filtered_df.groupby("NumOfProducts")["Exited"].mean()
st.bar_chart(product_churn)

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name='filtered_churn_data.csv',
    mime='text/csv',
)