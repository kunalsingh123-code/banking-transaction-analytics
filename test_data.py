import pandas as pd

customers = pd.read_csv("data/customers.csv")
transactions = pd.read_csv("data/transactions.csv")

print("CUSTOMERS")
print(customers.head())

print("\nTRANSACTIONS")
print(transactions.head())

print("\nCustomer Records:", len(customers))
print("Transaction Records:", len(transactions))