import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Blinkit Investor Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Blinkit Investor Dashboard")
st.markdown("### Investor Analysis Dashboard")

# Excel file project folder me honi chahiye
FILE_PATH = "Blinkit_Investor_Package.xlsx"

try:
    xls = pd.ExcelFile(FILE_PATH, engine="openpyxl")

    sheet = st.sidebar.selectbox(
        "Select Sheet",
        xls.sheet_names
    )

    df = pd.read_excel(FILE_PATH, sheet_name=sheet)

    st.subheader(f"📄 {sheet}")

    st.dataframe(df, use_container_width=True)

    # KPIs
    c1, c2, c3 = st.columns(3)

    c1.metric("Rows", len(df))
    c2.metric("Columns", len(df.columns))
    c3.metric("Numeric Columns", len(df.select_dtypes(include="number").columns))

    numeric = df.select_dtypes(include="number")

    if not numeric.empty:
        st.divider()

        st.subheader("📈 Line Chart")

        column = st.selectbox(
            "Select Numeric Column",
            numeric.columns
        )

        st.line_chart(numeric[column])

        st.subheader("📊 Bar Chart")
        st.bar_chart(numeric[column])

        st.subheader("📋 Summary")
        st.dataframe(numeric.describe())

except FileNotFoundError:
    st.error("Blinkit_Investor_Package.xlsx file project folder me nahi mili.")

except Exception as e:
    st.error(f"Error: {e}")
