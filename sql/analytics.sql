
-- 1. Total transactions
SELECT COUNT(*) AS total_transactions
FROM banking.transactions;


-- 2. Total successful transactions
SELECT COUNT(*) AS successful_transactions
FROM banking.transactions
WHERE status = 'Success';


-- 3. Total failed transactions
SELECT COUNT(*) AS failed_transactions
FROM banking.transactions
WHERE status = 'Failed';


-- 4. Total CREDIT amount
SELECT SUM(amount) AS total_credit
FROM banking.transactions
WHERE transaction_type = 'CREDIT'
AND status = 'Success';


-- 5. Total DEBIT amount
SELECT SUM(amount) AS total_debit
FROM banking.transactions
WHERE transaction_type = 'DEBIT'
AND status = 'Success';


-- 6. Customer-wise transaction amount
SELECT
    c.customer_name,
    SUM(t.amount) AS total_transaction_amount
FROM banking.customers c
JOIN banking.transactions t
ON c.customer_id = t.customer_id
WHERE t.status = 'Success'
GROUP BY c.customer_name
ORDER BY total_transaction_amount DESC
LIMIT 10;


-- 7. Payment mode analysis
SELECT
    payment_mode,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_amount
FROM banking.transactions
GROUP BY payment_mode
ORDER BY total_amount DESC;


-- 8. Monthly transaction analysis
SELECT
    DATE_TRUNC('month', transaction_date) AS transaction_month,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_amount
FROM banking.transactions
WHERE status = 'Success'
GROUP BY DATE_TRUNC('month', transaction_date)
ORDER BY transaction_month;
