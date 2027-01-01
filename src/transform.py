
import pandas as pd


def transform_data(customers, transactions):

    print("\nStarting data cleaning...")

    # 1. Remove duplicate transactions
    transactions = transactions.drop_duplicates(
        subset=["transaction_id"]
    )

    # 2. Remove records with missing important values
    transactions = transactions.dropna(
        subset=["transaction_id", "customer_id", "amount"]
    )

    # 3. Keep only positive transaction amounts
    transactions = transactions[
        transactions["amount"] > 0
    ]

    # 4. Keep transactions belonging to valid customers
    transactions = transactions[
        transactions["customer_id"].isin(customers["customer_id"])
    ]

    # 5. Standardize transaction status
    transactions["status"] = transactions["status"].str.title()

    # 6. Convert transaction date
    transactions["transaction_date"] = pd.to_datetime(
        transactions["transaction_date"]
    )

    print("Data cleaning completed!")
    print("Clean transactions:", len(transactions))

    return transactions


if __name__ == "__main__":

    customers = pd.read_csv("data/customers.csv")
    transactions = pd.read_csv("data/transactions.csv")

    clean_transactions = transform_data(
        customers,
        transactions
    )

    # Save cleaned data
    clean_transactions.to_csv(
        "data/clean_transactions.csv",
        index=False
    )

    print("Cleaned data saved successfully!")
