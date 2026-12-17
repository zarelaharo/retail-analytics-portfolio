# Project 1: Retail Customer Loyalty & Basket Behavior

**Timeline:** Weeks 1–4 · **Tools:** SQL (`sqlite3`), Excel/Sheets, Tableau Public

## Database Schema (`retail_practice.db`)
- `stores` — Vancouver-area retail locations (`store_id`, `store_name`, `neighbourhood`, `format`)
- `customers` — Loyalty members & guests (`customer_id`, `signup_date`, `loyalty_tier`, `age_group`, `home_store_id`)
- `products` — 20 retail SKUs across Skincare, Cosmetics, Pharmacy/OTC, Wellness, and Snacks (`brand_type`: Private Label vs. National Brand)
- `transactions` — 12 months of store visits (`transaction_id`, `customer_id`, `store_id`, `tx_date`, `tx_hour`, `payment_method`)
- `transaction_items` — Line-item purchases (`item_id`, `transaction_id`, `product_id`, `quantity`, `unit_price`, `discount_amount`)

## How to Practice
```bash
# 1. Build (or rebuild) the local database
python3 01-retail-loyalty-sql-tableau/setup_practice_db.py

# 2. Run interactive SQL queries
sqlite3 -header -column 01-retail-loyalty-sql-tableau/retail_practice.db
```

Start with [week1_sql_drills.sql](week1_sql_drills.sql) — 8 short business questions designed to get you writing real SQL on Day 1.
