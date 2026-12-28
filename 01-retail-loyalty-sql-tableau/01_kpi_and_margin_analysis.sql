-- ============================================================================
-- 01. Retail Loyalty, Store Performance & Category Profitability (SQLite)
-- ============================================================================
-- Run all queries:
--   sqlite3 -header -column 01-retail-loyalty-sql-tableau/retail_loyalty.db < 01-retail-loyalty-sql-tableau/01_kpi_and_margin_analysis.sql
-- ============================================================================

-- 1. Customer Distribution by Loyalty Tier
SELECT loyalty_tier, COUNT(*) AS total_customers
FROM customers
GROUP BY loyalty_tier
ORDER BY total_customers DESC;

-- 2. Accessible Private Label Assortment (Under $20)
SELECT product_name, category, unit_price
FROM products
WHERE brand_type = 'Private Label'
  AND unit_price < 20
ORDER BY unit_price DESC;

-- 3. Average List Gross Margin % by Category
SELECT category, ROUND(AVG((unit_price - unit_cost) * 100.0 / unit_price), 1) AS avg_margin_pct
FROM products
GROUP BY category
ORDER BY avg_margin_pct DESC;

-- 4. Net Revenue by Store Location
SELECT s.store_name, ROUND(SUM(ti.quantity * ti.unit_price - ti.discount_amount), 2) AS net_revenue
FROM transactions t
JOIN stores s ON t.store_id = s.store_id
JOIN transaction_items ti ON t.transaction_id = ti.transaction_id
GROUP BY s.store_name
ORDER BY net_revenue DESC;

-- 5. Loyalty Tier Economics: Visits, Net Revenue & Average Basket Size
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

-- 6. Peak Store Traffic Hours (Top 3 Busiest Hours for Staffing Alignment)
SELECT COUNT(DISTINCT t.transaction_id) AS visits, tx_hour
FROM transactions t
GROUP BY tx_hour
ORDER BY visits DESC
LIMIT 3;

-- 7. Top 10 High-Frequency VIP Shoppers (12+ Annual Visits)
SELECT c.customer_id, c.loyalty_tier, COUNT(t.transaction_id) AS visits
FROM customers c
JOIN transactions t ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.loyalty_tier
HAVING COUNT(t.transaction_id) >= 12
ORDER BY visits DESC
LIMIT 10;

-- 8. Category P&L Profitability: Units Sold, Net Revenue, Gross Profit & Margin %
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
