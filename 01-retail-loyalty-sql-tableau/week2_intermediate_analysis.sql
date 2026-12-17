-- ============================================================================
-- WEEK 2 INTERMEDIATE SQL ANALYSIS (Project 1: Retail Loyalty & Basket Behavior)
-- ============================================================================
-- Run all queries:
--   sqlite3 -header -column 01-retail-loyalty-sql-tableau/retail_practice.db < 01-retail-loyalty-sql-tableau/week2_intermediate_analysis.sql
-- ============================================================================

-- 1. Customer Lifetime Value (LTV) Summary using a CTE
WITH customer_spend AS (
    SELECT
        t.customer_id,
        SUM(ti.quantity * ti.unit_price - ti.discount_amount) AS total_spent
    FROM transactions t
    JOIN transaction_items ti ON t.transaction_id = ti.transaction_id
    GROUP BY t.customer_id
)
SELECT
    ROUND(AVG(total_spent), 2) AS avg_customer_ltv,
    ROUND(MAX(total_spent), 2) AS max_customer_spend,
    ROUND(MIN(total_spent), 2) AS min_customer_spend
FROM customer_spend;

-- 2. Repeat vs. One-Time Buyer Segmentation (CTE + CASE WHEN)
WITH customer_visits AS (
    SELECT
        customer_id,
        COUNT(transaction_id) AS visits
    FROM transactions
    GROUP BY customer_id
)
SELECT
    CASE
        WHEN visits = 1 THEN 'One-Time Buyer'
        WHEN visits BETWEEN 2 AND 5 THEN 'Occasional (2-5)'
        ELSE 'Loyal Regular (6+)'
    END AS buyer_type,
    COUNT(*) AS num_customers
FROM customer_visits
GROUP BY buyer_type
ORDER BY num_customers DESC;

-- 3. Market Basket Analysis — Top 5 Product Pairs Bought Together (Self-JOIN)
SELECT
    p1.product_name AS product_a,
    p2.product_name AS product_b,
    COUNT(*) AS times_bought_together
FROM transaction_items a
JOIN transaction_items b
  ON a.transaction_id = b.transaction_id
 AND a.product_id < b.product_id
JOIN products p1 ON a.product_id = p1.product_id
JOIN products p2 ON b.product_id = p2.product_id
GROUP BY product_a, product_b
ORDER BY times_bought_together DESC
LIMIT 5;

-- 4. Monthly Net Revenue & Year-to-Date Running Total (CTE + Window Function)
WITH monthly_sales AS (
    SELECT
        SUBSTR(t.tx_date, 1, 7) AS month,
        ROUND(SUM(ti.quantity * ti.unit_price - ti.discount_amount), 2) AS net_revenue
    FROM transactions t
    JOIN transaction_items ti ON t.transaction_id = ti.transaction_id
    GROUP BY month
)
SELECT
    month,
    net_revenue,
    ROUND(SUM(net_revenue) OVER (ORDER BY month), 2) AS ytd_revenue
FROM monthly_sales
ORDER BY month;

-- 5. Top 2 Revenue-Generating Products per Category (Chained CTE + RANK() Window Function)
WITH product_sales AS (
    SELECT
        p.category,
        p.product_name,
        ROUND(SUM(ti.quantity * ti.unit_price - ti.discount_amount), 2) AS net_revenue
    FROM transaction_items ti
    JOIN products p ON ti.product_id = p.product_id
    GROUP BY p.category, p.product_name
),
ranked AS (
    SELECT
        category,
        product_name,
        net_revenue,
        RANK() OVER (PARTITION BY category ORDER BY net_revenue DESC) AS category_rank
    FROM product_sales
)
SELECT category, category_rank, product_name, net_revenue
FROM ranked
WHERE category_rank <= 2
ORDER BY category, category_rank;
