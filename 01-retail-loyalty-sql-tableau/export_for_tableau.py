#!/usr/bin/env python3
"""Export clean, Tableau-ready CSV files from retail_practice.db for Project 1."""

from __future__ import annotations

import csv
import pathlib
import sqlite3

PROJECT_DIR = pathlib.Path(__file__).resolve().parent
DB_PATH = PROJECT_DIR / "retail_practice.db"
OUT_DIR = PROJECT_DIR / "data"


def export_query(conn: sqlite3.Connection, sql: str, out_path: pathlib.Path) -> int:
    cur = conn.execute(sql)
    headers = [desc[0] for desc in cur.description]
    rows = cur.fetchall()
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    return len(rows)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        main_sql = """
        SELECT
            ti.item_id,
            t.transaction_id,
            t.tx_date,
            t.tx_hour,
            t.payment_method,
            s.store_id,
            s.store_name,
            s.neighbourhood,
            s.format AS store_format,
            c.customer_id,
            c.signup_date,
            c.loyalty_tier,
            c.age_group,
            p.product_id,
            p.product_name,
            p.category,
            p.brand_type,
            ti.quantity,
            ti.unit_price,
            p.unit_cost,
            ti.discount_amount,
            ROUND(ti.quantity * ti.unit_price - ti.discount_amount, 2) AS net_revenue,
            ROUND((ti.unit_price - p.unit_cost) * ti.quantity - ti.discount_amount, 2) AS gross_profit
        FROM transaction_items ti
        JOIN transactions t ON ti.transaction_id = t.transaction_id
        JOIN stores s ON t.store_id = s.store_id
        JOIN customers c ON t.customer_id = c.customer_id
        JOIN products p ON ti.product_id = p.product_id
        ORDER BY t.tx_date, t.transaction_id, ti.item_id;
        """
        n_main = export_query(conn, main_sql, OUT_DIR / "retail_loyalty_tableau.csv")

        basket_sql = """
        SELECT
            p1.product_name AS product_a,
            p2.product_name AS product_b,
            p1.category AS category_a,
            p2.category AS category_b,
            COUNT(*) AS times_bought_together
        FROM transaction_items a
        JOIN transaction_items b
          ON a.transaction_id = b.transaction_id
         AND a.product_id < b.product_id
        JOIN products p1 ON a.product_id = p1.product_id
        JOIN products p2 ON b.product_id = p2.product_id
        GROUP BY p1.product_name, p2.product_name, p1.category, p2.category
        ORDER BY times_bought_together DESC
        LIMIT 15;
        """
        n_basket = export_query(conn, basket_sql, OUT_DIR / "market_basket_pairs.csv")

        print(f"Exported {n_main:,} rows -> {OUT_DIR / 'retail_loyalty_tableau.csv'}")
        print(f"Exported {n_basket:,} rows -> {OUT_DIR / 'market_basket_pairs.csv'}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
