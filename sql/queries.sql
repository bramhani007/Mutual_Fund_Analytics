-- 1. Total Schemes
SELECT COUNT(*) FROM fund_master;

-- 2. Total Transactions
SELECT COUNT(*) FROM investor_transactions;

-- 3. Average NAV
SELECT AVG(nav) FROM nav_history;

-- 4. Top 10 Largest Funds
SELECT scheme_name, aum_cr
FROM fund_master
ORDER BY aum_cr DESC
LIMIT 10;

-- 5. Total Investment by State
SELECT state,
       SUM(amount_inr) AS total_investment
FROM investor_transactions
GROUP BY state
ORDER BY total_investment DESC;

-- 6. Transaction Count by Type
SELECT transaction_type,
       COUNT(*) AS total
FROM investor_transactions
GROUP BY transaction_type;

-- 7. Average Expense Ratio
SELECT AVG(expense_ratio)
FROM scheme_performance;

-- 8. Schemes by Category
SELECT category,
       COUNT(*)
FROM fund_master
GROUP BY category;

-- 9. Highest 5-Year Returns
SELECT scheme_name,
       returns_5y
FROM scheme_performance
ORDER BY returns_5y DESC
LIMIT 10;

-- 10. KYC Status Distribution
SELECT kyc_status,
       COUNT(*)
FROM investor_transactions
GROUP BY kyc_status;