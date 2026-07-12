import mysql.connector
import pandas as pd

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="harikrishna27@",
    database="ecommerce_sales"
)

# Read data from table
query = "SELECT * FROM sample_superstore"

df = pd.read_sql(query, conn)

# Display first 5 rows
print(df.head())

# Close connection
conn.close()