-- Recency, frequency and monetary value per customer, scored 1 to 5
WITH base AS (
    SELECT customer_id,
           CAST(julianday('2026-12-01') - julianday(MAX(order_date)) AS INTEGER) AS recency,
           COUNT(*) AS frequency,
           ROUND(SUM(amount), 2) AS monetary
    FROM orders GROUP BY customer_id
)
SELECT *,
       NTILE(5) OVER (ORDER BY recency DESC, customer_id) AS r_score,
       NTILE(5) OVER (ORDER BY frequency, customer_id) AS f_score,
       NTILE(5) OVER (ORDER BY monetary, customer_id) AS m_score
FROM base
