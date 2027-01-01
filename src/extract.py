
import pandas as pd

def extract_data():

    # Read customer data
    customers = pd.read_csv("data/customers.csv")

    # Read transaction data
    transactions = pd.read_csv("data/transactions.csv")

    print("Customer data extracted:", len(customers))
    print("Transaction data extracted:", len(transactions))

    return customers, transactions


if __name__ == "__main__":

    customers, transactions = extract_data()

    print("\nCustomer Preview:")
    print(customers.head())

    print("\nTransaction Preview:")
    print(transactions.head())
