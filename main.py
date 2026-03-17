import streamlit as st
import pandas as pd
from financial_extractor import extract_financial_data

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

# -------- RIGHT SIDE --------
with col2:
    st.subheader("Extracted Data")

    if extract and article:
        with st.spinner("Extracting..."):
            df = extract_financial_data(article)
        st.table(df)
    else:
        st.table(pd.DataFrame({"Measure": ["Company Name", "Stock Symbol", "Revenue", "Net Income", "EPS"], "Value": ["", "", "", "", ""]}))
