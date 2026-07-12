import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="E-Commerce Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 E-Commerce Sales Analytics Dashboard")
st.markdown("Analyze sales performance using interactive filters and charts.")

# ----------------------------
# Database Connection
# ----------------------------
@st.cache_resource
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="harikrishna27@",   # Change if needed
        database="ecommerce_sales"
    )

# ----------------------------
# Load Data
# ----------------------------
@st.cache_data
def load_data():
    conn = get_connection()
    query = "SELECT * FROM sample_superstore"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

df = load_data()

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("🔍 Filters")

region = st.sidebar.selectbox(
    "Region",
    ["All"] + sorted(df["Region"].unique().tolist())
)

category = st.sidebar.selectbox(
    "Category",
    ["All"] + sorted(df["Category"].unique().tolist())
)

segment = st.sidebar.selectbox(
    "Segment",
    ["All"] + sorted(df["Segment"].unique().tolist())
)

filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == region
    ]

if category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == category
    ]

if segment != "All":
    filtered_df = filtered_df[
        filtered_df["Segment"] == segment
    ]

# ----------------------------
# KPI Cards
# ----------------------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = len(filtered_df)
avg_sales = filtered_df["Sales"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📈 Total Profit", f"${total_profit:,.2f}")
col3.metric("📦 Total Orders", total_orders)
col4.metric("📊 Average Sales", f"${avg_sales:,.2f}")

st.divider()

# ----------------------------
# Sales by Category & Region
# ----------------------------
col1, col2 = st.columns(2)

with col1:

    st.subheader("📊 Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig1 = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Category"
    )

    st.plotly_chart(fig1, use_container_width=True)

with col2:

    st.subheader("🥧 Sales by Region")

    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        region_sales,
        values="Sales",
        names="Region",
        title="Sales by Region"
    )

    st.plotly_chart(fig2, use_container_width=True)

# ----------------------------
# Top Customers
# ----------------------------
st.subheader("🏆 Top 10 Customers")

top_customers = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig3 = px.bar(
    top_customers,
    x="Customer Name",
    y="Sales",
    color="Sales",
    title="Top 10 Customers"
)

st.plotly_chart(fig3, use_container_width=True)

# ----------------------------
# Monthly Sales Trend
# ----------------------------
filtered_df["Order Date"] = pd.to_datetime(
    filtered_df["Order Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

filtered_df = filtered_df.dropna(subset=["Order Date"])

monthly_sales = (
    filtered_df.groupby(
        filtered_df["Order Date"].dt.to_period("M")
    )["Sales"]
    .sum()
    .reset_index()
)

monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)

st.subheader("📈 Monthly Sales Trend")

fig4 = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig4, use_container_width=True)
# ----------------------------
# Profit by Category
# ----------------------------
st.subheader("💰 Profit by Category")

profit_category = (
    filtered_df.groupby("Category")["Profit"]
    .sum()
    .reset_index()
)

fig5 = px.bar(
    profit_category,
    x="Category",
    y="Profit",
    color="Category",
    title="Profit by Category"
)

st.plotly_chart(fig5, use_container_width=True)

# ----------------------------
# Top 10 States
# ----------------------------
st.subheader("🏙️ Top 10 States")

top_states = (
    filtered_df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig6 = px.bar(
    top_states,
    x="State",
    y="Sales",
    color="Sales",
    title="Top 10 States"
)

st.plotly_chart(fig6, use_container_width=True)

# ----------------------------
# Top 10 Products
# ----------------------------
st.subheader("📦 Top 10 Products")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig7 = px.bar(
    top_products,
    x="Product Name",
    y="Sales",
    color="Sales",
    title="Top 10 Products"
)

fig7.update_layout(
    xaxis_tickangle=-45,
    height=600
)

st.plotly_chart(fig7, use_container_width=True)

# ----------------------------
# Dataset Preview
# ----------------------------
st.subheader("📋 Dataset Preview")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ----------------------------
# Download Button
# ----------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv",
    key="download_csv"
)

# ----------------------------
# Footer
# ----------------------------
st.markdown("---")

st.markdown(
    """
    <div style='text-align:center'>
        <h3>👨‍💻 Developed by <span style='color:#1f77b4'>Harikrishna S</span></h3>
        <p>E-Commerce Sales Analytics Dashboard</p>
        <p>Python | MySQL | Streamlit | Plotly</p>
    </div>
    """,
    unsafe_allow_html=True
)