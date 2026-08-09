-- Daily summary: count, min, max, avg price

SELECT 
    DATA_TRUNC('day', date) AS day,
    COUNT(*) AS total_days,
    MIN(price) AS min_price,
    MAX(price) AS max_price,
    AVG(price) AS avg_price
FROM bitcoin_prices
GROUP BY day
ORDER BY day;