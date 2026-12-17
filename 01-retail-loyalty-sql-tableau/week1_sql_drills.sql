-- ============================================================================
-- WEEK 1 INTERACTIVE SQL DRILLS (Vancouver Retail Loyalty Database) — COMPLETED!
-- ============================================================================
-- Run all queries:
--   sqlite3 -header -column 01-retail-loyalty-sql-tableau/retail_practice.db < 01-retail-loyalty-sql-tableau/week1_sql_drills.sql
-- ============================================================================

-- DRILL 1 (Warm-Up): How many customers are in each loyalty_tier?
SELECT loyalty_tier, COUNT(*) AS total
FROM customers
GROUP BY loyalty_tier
ORDER BY total DESC;

-- DRILL 2 (Filtering): Private Label products priced under $20
SELECT product_name, category, unit_price
FROM products
WHERE brand_type = 'Private Label'
  AND unit_price < 20
ORDER BY unit_price DESC;

-- DRILL 3 (Unit Economics): Average list gross margin % by category
SELECT category, ROUND(AVG((unit_price - unit_cost) * 100.0 / unit_price), 1) AS avg_margin_pct
FROM products
GROUP BY category
ORDER BY avg_margin_pct DESC;

-- DRILL 4 (JOIN #1): Total net revenue by store_name
SELECT s.store_name, ROUND(SUM(ti.quantity * ti.unit_price - ti.discount_amount), 2) AS net_revenue
FROM transactions t
JOIN stores s ON t.store_id = s.store_id
JOIN transaction_items ti ON t.transaction_id = ti.transaction_id
GROUP BY s.store_name
ORDER BY net_revenue DESC;

-- DRILL 5 (Customer Behavior): Visits, net revenue & avg basket by loyalty_tier
SELECT
    c.loyalty_tier,
    COUNT(DISTINCT t.transaction_id) AS total_visits,
    ROUND(SUM(ti.quantity * ti.unit_price - ti.discount_amount), 2) AS net_revenue,
    ROUND(SUM(ti.quantity * ti.unit_price - ti.discount_amount) / COUNT(DISTINCT t.transaction_id), 2) AS avg_basket
FROM customers c
JOIN transactions t ON c.customer_id = t.customer_id
JOIN transaction_items ti ON t.transaction_id = ti.transaction_id
GROUP BY c.loyalty_tier
ORDER BY avg_basket DESC;

-- DRILL 6 (Peak Staffing — Shoppers Supervisor Lens): Top 3 busiest hours
SELECT COUNT(DISTINCT t.transaction_id) AS visits, tx_hour
FROM transactions t
GROUP BY tx_hour
ORDER BY visits DESC
LIMIT 3;

-- DRILL 7 (HAVING Clause): Top 10 VIP frequent shoppers (12+ visits)
SELECT c.customer_id, c.loyalty_tier, COUNT(t.transaction_id) AS visits
FROM customers c
JOIN transactions t ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.loyalty_tier
HAVING COUNT(t.transaction_id) >= 12
ORDER BY visits DESC
LIMIT 10;

-- DRILL 8 (Boss Challenge — Category Profitability): Units, revenue, profit & margin %
SELECT
    p.category,
    SUM(ti.quantity) AS total_units_sold,
    ROUND(SUM(ti.quantity * ti.unit_price - ti.discount_amount), 2) AS net_revenue,
    ROUND(SUM((ti.unit_price - p.unit_cost) * ti.quantity - ti.discount_amount), 2) AS gross_profit,
    ROUND(SUM((ti.unit_price - p.unit_cost) * ti.quantity - ti.discount_amount) * 100.0 / SUM(ti.quantity * ti.unit_price - ti.discount_amount), 1) AS profit_margin_pct
FROM transaction_items ti
JOIN products p ON ti.product_id = p.product_id
GROUP BY p.category
ORDER BY gross_profit DESC;
