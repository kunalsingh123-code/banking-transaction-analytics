
CREATE SCHEMA IF NOT EXISTS banking;

-- Customer table
CREATE TABLE IF NOT EXISTS banking.customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100),
    city VARCHAR(100),
    email VARCHAR(150),
    phone VARCHAR(20),
    account_type VARCHAR(20)
);

-- Transaction table
CREATE TABLE IF NOT EXISTS banking.transactions (
    transaction_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20),
    transaction_type VARCHAR(20),
    amount NUMERIC(12,2),
    transaction_date DATE,
    payment_mode VARCHAR(20),
    status VARCHAR(20),

    FOREIGN KEY (customer_id)
    REFERENCES banking.customers(customer_id)
);
