-- Find the 5 days with highest BTC price

SELECT date, price
FROM bitcoin_prices
ORDER BY price DESC
LIMIT 5;