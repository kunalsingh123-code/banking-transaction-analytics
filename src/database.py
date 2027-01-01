
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

load_dotenv()

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)


def get_banking_summary():
    query = text("""
        SELECT
            COUNT(*) AS total_transactions,
            COUNT(*) FILTER (WHERE status = 'Success')
                AS successful_transactions,
            COUNT(*) FILTER (WHERE status = 'Failed')
                AS failed_transactions,
            COALESCE(
                SUM(amount) FILTER (
                    WHERE transaction_type = 'CREDIT'
                    AND status = 'Success'
                ), 0
            ) AS total_credit,
            COALESCE(
                SUM(amount) FILTER (
                    WHERE transaction_type = 'DEBIT'
                    AND status = 'Success'
                ), 0
            ) AS total_debit
        FROM banking.transactions;
    """)

    with engine.connect() as connection:
        result = connection.execute(query).mappings().one()

    return dict(result)
