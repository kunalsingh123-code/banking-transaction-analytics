
from sqlalchemy import text
from database import engine

queries = {
    "Customers": "SELECT COUNT(*) FROM banking.customers",
    "Transactions": "SELECT COUNT(*) FROM banking.transactions",
    "Duplicate Transactions": """
        SELECT COUNT(*) FROM (
            SELECT transaction_id
            FROM banking.transactions
            GROUP BY transaction_id
            HAVING COUNT(*) > 1
        ) AS duplicates
    """,
    "Invalid Amounts": """
        SELECT COUNT(*)
        FROM banking.transactions
        WHERE amount <= 0
    """,
    "Transactions Without Customer": """
        SELECT COUNT(*)
        FROM banking.transactions t
        LEFT JOIN banking.customers c
        ON t.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """
}

with engine.connect() as connection:
    print("\nBANKING DATA VALIDATION")
    print("-" * 35)

    for name, query in queries.items():
        result = connection.execute(text(query)).scalar()
        print(f"{name}: {result}")

print("\nValidation completed!")
