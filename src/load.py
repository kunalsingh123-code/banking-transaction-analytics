
import pandas as pd
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

# Load database credentials
load_dotenv()

# Create database connection
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# Read CSV files
customers = pd.read_csv("data/customers.csv")

transactions = pd.read_csv(
    "data/clean_transactions.csv"
)

# Convert transaction date
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.date

# Load data into PostgreSQL
with engine.begin() as connection:

    # Clear old data before loading again
    connection.execute(
        text("TRUNCATE TABLE banking.transactions, banking.customers")
    )

    customers.to_sql(
        "customers",
        con=connection,
        schema="banking",
        if_exists="append",
        index=False
    )

    transactions.to_sql(
        "transactions",
        con=connection,
        schema="banking",
        if_exists="append",
        index=False
    )

print("Data loaded successfully!")

print("Customers loaded:", len(customers))
print("Transactions loaded:", len(transactions))
