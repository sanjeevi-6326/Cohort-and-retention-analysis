WITH first_order AS (
  SELECT customer_id, MIN(CAST(substr(order_date,6,2) AS INT)) AS cohort
  FROM orders GROUP BY customer_id),
activity AS (
  SELECT DISTINCT f.cohort, o.customer_id,
         CAST(substr(o.order_date,6,2) AS INT) - f.cohort AS month_no
  FROM orders o JOIN first_order f USING (customer_id))
SELECT cohort, month_no, COUNT(*) AS active
FROM activity GROUP BY cohort, month_no ORDER BY cohort, month_no;
