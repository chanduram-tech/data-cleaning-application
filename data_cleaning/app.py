import streamlit as st
import pandas as pd
from utils.cleaning import clean_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Data Cleaning Dashboard", layout="wide")

# ---------------- DARK MODE ----------------
dark_mode = st.toggle("🌙 Dark Mode")

if dark_mode:
    st.markdown("""
    <style>
    body { background-color: #0f172a; color: white; }
    .stApp { background-color: #0f172a; color: white; }
    </style>
    """, unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("📊 Data Cleaning Dashboard")

# ---------------- FILE UPLOAD ----------------
uploaded_file = st.file_uploader("Upload your dataset", type=["csv", "xlsx"])

if uploaded_file:

    # ---------------- READ FILE ----------------
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    # ---------------- DASHBOARD METRICS ----------------
    st.subheader("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())

    # ---------------- BEFORE PREVIEW ----------------
    st.subheader("Before Cleaning")
    st.dataframe(df.head(), use_container_width=True)

    # ---------------- TOGGLES ----------------
    st.subheader("Cleaning Options")

    col1, col2, col3 = st.columns(3)

    with col1:
        remove_nulls = st.toggle("Handle Missing Values", value=True)

    with col2:
        remove_duplicates = st.toggle("Remove Duplicates", value=True)

    with col3:
        lowercase_text = st.toggle("Clean Text", value=True)

    # ---------------- BUTTON ----------------
    if st.button("🚀 Start Cleaning"):

        with st.spinner("Cleaning data..."):
            cleaned_df, logs = clean_data(
                df,
                remove_nulls,
                remove_duplicates,
                lowercase_text
            )

        st.success("Cleaning Completed!")

        # ---------------- COMPARISON ----------------
        st.subheader("Before vs After Comparison")

        col1, col2 = st.columns(2)

        with col1:
            st.write("Before")
            st.dataframe(df.head(), use_container_width=True)

        with col2:
            st.write("After")
            st.dataframe(cleaned_df.head(), use_container_width=True)

        # ---------------- DOWNLOAD ----------------
        st.subheader("Download Cleaned Data")

        file_format = st.selectbox("Select format", ["CSV", "Excel"])

        if file_format == "CSV":
            data = cleaned_df.to_csv(index=False).encode("utf-8")
            st.download_button("📥 Download CSV", data, "cleaned_data.csv")

        else:
            from io import BytesIO
            buffer = BytesIO()
            cleaned_df.to_excel(buffer, index=False)
            st.download_button("📥 Download Excel", buffer.getvalue(), "cleaned_data.xlsx")

        # ---------------- LOGS ----------------
        st.subheader("Cleaning Logs")
        for log in logs:
            st.write(log)