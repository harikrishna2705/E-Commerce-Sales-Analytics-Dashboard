import mysql.connector
import pandas as pd

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="harikrishna27@",
    database="ecommerce_sales"
)

# Read data from MySQL
query = "SELECT * FROM sample_superstore"
df = pd.read_sql(query, conn)

# =========================
# DATA INFORMATION
# =========================
print("=" * 50)
print("DATA INFORMATION")
print("=" * 50)
print(df.info())

print("\n" + "=" * 50)
print("FIRST 5 ROWS")
print("=" * 50)
print(df.head())

print("\n" + "=" * 50)
print("DATA SHAPE")
print("=" * 50)
print(df.shape)

print("\n" + "=" * 50)
print("COLUMN NAMES")
print("=" * 50)
print(df.columns)

print("\n" + "=" * 50)
print("SUMMARY STATISTICS")
print("=" * 50)
print(df.describe())

# =========================
# BUSINESS ANALYSIS
# =========================

print("\n" + "=" * 50)
print("TOTAL SALES")
print("=" * 50)
print(df["Sales"].sum())

print("\n" + "=" * 50)
print("TOTAL PROFIT")
print("=" * 50)
print(df["Profit"].sum())

print("\n" + "=" * 50)
print("AVERAGE SALES")
print("=" * 50)
print(df["Sales"].mean())

print("\n" + "=" * 50)
print("HIGHEST SALE")
print("=" * 50)
print(df["Sales"].max())

print("\n" + "=" * 50)
print("LOWEST SALE")
print("=" * 50)
print(df["Sales"].min())

print("\n" + "=" * 50)
print("SALES BY CATEGORY")
print("=" * 50)
print(df.groupby("Category")["Sales"].sum())

print("\n" + "=" * 50)
print("PROFIT BY CATEGORY")
print("=" * 50)
print(df.groupby("Category")["Profit"].sum())

print("\n" + "=" * 50)
print("SALES BY REGION")
print("=" * 50)
print(df.groupby("Region")["Sales"].sum())

print("\n" + "=" * 50)
print("SALES BY SEGMENT")
print("=" * 50)
print(df.groupby("Segment")["Sales"].sum())

print("\n" + "=" * 50)
print("TOP 10 CUSTOMERS")
print("=" * 50)
print(
    df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n" + "=" * 50)
print("TOP 10 STATES")
print("=" * 50)
print(
    df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Close connection
conn.close()