USE finance_db;

-- 1) Daily GMV
SELECT date_trunc('day', ts) AS day, SUM(amount) AS gmv
FROM txn_curated
GROUP BY date_trunc('day', ts)
ORDER BY day DESC
LIMIT 30;

-- 2) Top merchants in last 30 days
SELECT merchant, ROUND(SUM(amount),2) AS gmv
FROM txn_curated
WHERE ts >= date_sub(current_timestamp(), 30)
GROUP BY merchant
ORDER BY gmv DESC
LIMIT 10;

-- 3) City-category heatmap
SELECT city, category, ROUND(SUM(amount),2) AS gmv
FROM txn_curated
GROUP BY city, category
ORDER BY gmv DESC
LIMIT 50;

-- 4) Simple fraud flag rate by merchant
SELECT merchant, AVG(is_fraud_flag) AS fraud_rate, COUNT(*) AS n
FROM txn_curated
GROUP BY merchant
HAVING COUNT(*) > 100
ORDER BY fraud_rate DESC
LIMIT 20;
