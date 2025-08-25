-- Author: Anish Sharma
USE finance_db;

-- 1) Daily GMV (Hive-friendly day truncation)
SELECT from_unixtime(unix_timestamp(ts,'yyyy-MM-dd HH:mm:ss'),'yyyy-MM-dd') AS day,
       ROUND(SUM(amount),2) AS gmv
FROM txn_curated
GROUP BY from_unixtime(unix_timestamp(ts,'yyyy-MM-dd HH:mm:ss'),'yyyy-MM-dd')
ORDER BY day DESC
LIMIT 30;

-- 2) Top merchants in last 30 days
SELECT merchant, ROUND(SUM(amount),2) AS gmv
FROM txn_curated
WHERE ts >= from_unixtime(unix_timestamp(date_sub(current_date(), 30)))
GROUP BY merchant
ORDER BY gmv DESC
LIMIT 10;

-- 3) City-category heatmap
SELECT city, category, ROUND(SUM(amount),2) AS gmv
FROM txn_curated
GROUP BY city, category
ORDER BY gmv DESC
LIMIT 50;

-- 4) Simple fraud flag rate by merchant (n>100)
SELECT merchant, AVG(is_fraud_flag) AS fraud_rate, COUNT(*) AS n
FROM txn_curated
GROUP BY merchant
HAVING COUNT(*) > 100
ORDER BY fraud_rate DESC
LIMIT 20;
