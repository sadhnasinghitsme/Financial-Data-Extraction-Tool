import  streamlit as st

st.title('Financial Data Extraction Tool')

import streamlit as st
import pandas as pd
import re

st.set_page_config(layout="wide")

st.title("Financial Data Extractor")

# Create two columns
col1, col2 = st.columns(2)

# -------- LEFT SIDE --------
with col1:
    st.subheader("Paste News Article")

    article = st.text_area(
        "Enter news article here:",
        height=300
    )

    extract = st.button("Extract")


# Function to extract financial data
def extract_data(text):
    company = "Not Found"
    revenue = "Not Found"
    eps = "Not Found"
    stock_symbol = "Not Found"
    net_income = "Not Found"

    company_match = re.search(r"([A-Z][a-zA-Z]+ (Inc|Corporation|Corp|Ltd|Limited|Company))", text)
    revenue_match = re.search(r"revenue.*?\$?([\d\.]+\s?(billion|million))", text, re.I)
    eps_match = re.search(r"EPS.*?\$?([\d\.]+)", text, re.I)

    if company_match:
        company = company_match.group()

    if revenue_match:
        revenue = revenue_match.group(1)

    if eps_match:
        eps = eps_match.group(1)

    data = {
        "Measure": [
            "Company Name",
            "Revenue",
            "EPS",
            "Stock Symbol",
            "Net Income"
        ],
        "Value": [
            company,
            revenue,
            eps,
            stock_symbol,
            net_income
        ]
    }

    df = pd.DataFrame(data)

    return df

# -------- RIGHT SIDE --------
with col2:
    st.subheader("Extracted Data")

    if extract and article:
        df = extract_data(article)
        st.table(df)
    else:
        df = pd.DataFrame({
            "Measure": ["Company Name", "Revenue", "EPS"],
            "Value": ["", "", ""]
        })
        st.table(df)
