
import pandas as pd
import random
from faker import Faker

# Create Faker object
fake = Faker("en_IN")

# Generate customers
customers = []

for i in range(1, 101):
    customers.append({
        "customer_id": f"CUST{i:04d}",
        "customer_name": fake.name(),
        "city": fake.city(),
        "email": fake.email(),
        "phone": fake.msisdn()[:10],
        "account_type": random.choice(["Savings", "Current"])
    })

# Convert customers into DataFrame
customers_df = pd.DataFrame(customers)

# Generate transactions
transactions = []

for i in range(1, 1001):
    transactions.append({
        "transaction_id": f"TXN{i:06d}",
        "customer_id": random.choice(customers)["customer_id"],
        "transaction_type": random.choice(["CREDIT", "DEBIT"]),
        "amount": round(random.uniform(100, 100000), 2),
        "transaction_date": fake.date_between(
            start_date="-90d",
            end_date="today"
        ),
        "payment_mode": random.choice(["UPI", "NEFT", "IMPS", "ATM"]),
        "status": random.choice(["Success", "Success", "Success", "Failed"])
    })

# Convert transactions into DataFrame
transactions_df = pd.DataFrame(transactions)

# Save CSV files
customers_df.to_csv("data/customers.csv", index=False)
transactions_df.to_csv("data/transactions.csv", index=False)

print("Banking datasets generated successfully!")
print("Total Customers:", len(customers_df))
print("Total Transactions:", len(transactions_df))
