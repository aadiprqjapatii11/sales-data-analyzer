import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io

st.set_page_config(
    page_title="Sales Data Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Data Analyzer")
st.write("Analyze sales data and generate business insights.")

uploaded_file = st.file_uploader(
    "Upload your Sales CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    required_columns = ["Product", "Sales", "Quantity"]

    if all(col in df.columns for col in required_columns):

        st.subheader("Sales Dataset")
        st.dataframe(df, use_container_width=True)

        total_sales = df["Sales"].sum()
        total_quantity = df["Quantity"].sum()
        total_products = df["Product"].nunique()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Revenue", f"₹{total_sales:,.2f}")
        col2.metric("Total Quantity", int(total_quantity))
        col3.metric("Unique Products", total_products)

        st.subheader("Product Sales Analysis")

        product_sales = df.groupby("Product")["Sales"].sum()

        st.bar_chart(product_sales)

        st.subheader("Sales Summary")
        st.write(df.describe())

        st.subheader("Download Reports")

        excel_buffer = io.BytesIO()

        with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
                df.to_excel(writer, index=False, sheet_name="Sales Data")
                df.describe().to_excel(writer, sheet_name="Sales Summary")

        st.download_button(
                label="Download Excel Report",
                data=excel_buffer.getvalue(),
                file_name="sales_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

        st.success("Sales analysis completed successfully!")

    else:
        st.error(
            "CSV must contain Product, Sales and Quantity columns."
        )

else:
    st.info("Please upload a CSV file to start analysis.")

    sample_data = pd.DataFrame({
        "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
        "Sales": [50000, 30000, 20000, 45000, 35000],
        "Quantity": [2, 3, 2, 2, 4]
    })

    st.subheader("Sample Sales Data")
    st.dataframe(sample_data, use_container_width=True)
