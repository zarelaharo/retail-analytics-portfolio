#!/usr/bin/env python3
"""Build a reproducible SQLite relational database for the Vancouver Retail Loyalty & Basket Behavior analysis."""

from __future__ import annotations

import datetime as dt
import pathlib
import random
import sqlite3

DB_PATH = pathlib.Path(__file__).resolve().parent / "retail_loyalty.db"


def create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        DROP TABLE IF EXISTS transaction_items;
        DROP TABLE IF EXISTS transactions;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;
        DROP TABLE IF EXISTS stores;

        CREATE TABLE stores (
            store_id INTEGER PRIMARY KEY,
            store_name TEXT NOT NULL,
            neighbourhood TEXT NOT NULL,
            format TEXT NOT NULL
        );

        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            signup_date TEXT NOT NULL,
            loyalty_tier TEXT NOT NULL,
            age_group TEXT NOT NULL,
            home_store_id INTEGER NOT NULL REFERENCES stores(store_id)
        );

        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            brand_type TEXT NOT NULL,
            unit_price REAL NOT NULL,
            unit_cost REAL NOT NULL
        );

        CREATE TABLE transactions (
            transaction_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
            store_id INTEGER NOT NULL REFERENCES stores(store_id),
            tx_date TEXT NOT NULL,
            tx_hour INTEGER NOT NULL,
            payment_method TEXT NOT NULL
        );

        CREATE TABLE transaction_items (
            item_id INTEGER PRIMARY KEY,
            transaction_id INTEGER NOT NULL REFERENCES transactions(transaction_id),
            product_id INTEGER NOT NULL REFERENCES products(product_id),
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            discount_amount REAL NOT NULL
        );
        """
    )


def seed_data(conn: sqlite3.Connection) -> None:
    rng = random.Random(42)

    stores = [
        (1, "Westside Pharmacy & Beauty", "Kitsilano", "Urban Flagship"),
        (2, "Robson Street Express", "Downtown Vancouver", "High-Traffic Express"),
        (3, "Metrotown Health Centre", "Burnaby", "Mall Anchor"),
        (4, "Richmond Wellness Hub", "Richmond", "Suburban"),
    ]
    conn.executemany("INSERT INTO stores VALUES (?, ?, ?, ?)", stores)

    products = [
        # Skincare (high margin, strong pair affinity)
        (101, "Hydrating Daily Cleanser", "Skincare", "National Brand", 22.00, 11.50),
        (102, "Barrier Repair Moisturizer", "Skincare", "National Brand", 28.00, 14.00),
        (103, "SPF 50 Invisible Fluid", "Skincare", "Private Label", 19.50, 6.20),
        (104, "Vitamin C Glow Serum", "Skincare", "Private Label", 26.00, 8.10),
        # Cosmetics
        (201, "Volumizing Mascara", "Cosmetics", "National Brand", 16.50, 8.80),
        (202, "Tinted Lip Balm", "Cosmetics", "Private Label", 9.50, 2.90),
        (203, "Longwear Concealer", "Cosmetics", "National Brand", 21.00, 11.20),
        (204, "Setting Mist Spray", "Cosmetics", "Private Label", 15.00, 4.80),
        # Wellness / Vitamins (strong repeat + pair affinity)
        (301, "Vitamin D3 Drops", "Wellness", "Private Label", 14.00, 4.10),
        (302, "Omega-3 Fish Oil", "Wellness", "National Brand", 24.50, 13.00),
        (303, "Magnesium Sleep Complex", "Wellness", "Private Label", 18.50, 5.50),
        (304, "Daily Probiotic 30ct", "Wellness", "National Brand", 32.00, 18.50),
        # Pharmacy / OTC
        (401, "Extra Strength Ibuprofen", "Pharmacy OTC", "Private Label", 10.50, 3.10),
        (402, "Allergy Relief 24hr", "Pharmacy OTC", "National Brand", 23.00, 13.80),
        (403, "Cold & Flu Daytime", "Pharmacy OTC", "National Brand", 17.50, 10.20),
        (404, "First Aid Bandage Kit", "Pharmacy OTC", "Private Label", 8.50, 2.40),
        # Snacks & Beverages (high traffic, lower basket value)
        (501, "Sparkling Electrolyte Water", "Snacks & Bev", "National Brand", 3.75, 2.10),
        (502, "Protein Crunch Bar", "Snacks & Bev", "Private Label", 3.25, 1.15),
        (503, "Matcha Cold Brew", "Snacks & Bev", "National Brand", 4.95, 2.85),
        (504, "Trail Mix Snack Pack", "Snacks & Bev", "Private Label", 4.25, 1.45),
    ]
    conn.executemany("INSERT INTO products VALUES (?, ?, ?, ?, ?, ?)", products)
    price_by_id = {p[0]: p[4] for p in products}

    # Customers (420 customers across 4 tiers)
    tiers = ["Guest", "Member", "Silver", "Gold"]
    tier_weights = [0.28, 0.36, 0.22, 0.14]
    age_groups = ["18-24", "25-34", "35-44", "45-54", "55+"]
    age_weights = [0.14, 0.29, 0.24, 0.18, 0.15]
    store_weights = [0.28, 0.30, 0.24, 0.18]

    start_date = dt.date(2025, 1, 1)
    customers = []
    customer_meta: dict[int, tuple[str, int, dt.date]] = {}

    for cid in range(1, 421):
        tier = rng.choices(tiers, weights=tier_weights, k=1)[0]
        age = rng.choices(age_groups, weights=age_weights, k=1)[0]
        home_store = rng.choices([1, 2, 3, 4], weights=store_weights, k=1)[0]
        # Higher tiers tend to have signed up earlier in the year
        max_offset = 180 if tier in ("Gold", "Silver") else 330
        signup = start_date + dt.timedelta(days=rng.randint(0, max_offset))
        customers.append((cid, signup.isoformat(), tier, age, home_store))
        customer_meta[cid] = (tier, home_store, signup)

    conn.executemany("INSERT INTO customers VALUES (?, ?, ?, ?, ?)", customers)

    # Transactions & line items (12 months: 2025-01-01 to 2025-12-31)
    end_date = dt.date(2025, 12, 31)
    hours = list(range(9, 22))
    hour_weights = [3, 5, 7, 9, 10, 8, 9, 13, 15, 14, 10, 6, 3]
    payment_methods = ["Credit", "Debit", "Mobile Tap", "Loyalty Points"]

    tier_visit_range = {
        "Guest": (1, 3),
        "Member": (2, 7),
        "Silver": (5, 12),
        "Gold": (9, 18),
    }

    # Natural product pairs for market basket analysis
    bundle_pairs = {
        101: 102,  # Cleanser -> Moisturizer
        102: 103,  # Moisturizer -> SPF
        301: 302,  # Vitamin D3 -> Omega-3
        201: 202,  # Mascara -> Lip Balm
        501: 502,  # Electrolyte Water -> Protein Bar
    }

    tx_rows = []
    item_rows = []
    tx_id = 1
    item_id = 1

    for cid, (tier, home_store, signup) in customer_meta.items():
        low, high = tier_visit_range[tier]
        n_visits = rng.randint(low, high)
        active_days = max(1, (end_date - signup).days)

        for _ in range(n_visits):
            # Simulate realistic churn: some Guests stop visiting late in the year
            if tier == "Guest" and rng.random() < 0.35:
                offset = rng.randint(0, max(1, min(active_days, 120)))
            else:
                offset = rng.randint(0, active_days)

            tx_date = signup + dt.timedelta(days=offset)
            # 80% chance customer shops at home store
            store_id = home_store if rng.random() < 0.80 else rng.choice([1, 2, 3, 4])
            tx_hour = rng.choices(hours, weights=hour_weights, k=1)[0]

            if tier == "Gold":
                pay = rng.choices(payment_methods, weights=[0.42, 0.20, 0.23, 0.15], k=1)[0]
                basket_size = rng.choices([2, 3, 4, 5], weights=[0.25, 0.38, 0.25, 0.12], k=1)[0]
            elif tier == "Silver":
                pay = rng.choices(payment_methods, weights=[0.40, 0.28, 0.22, 0.10], k=1)[0]
                basket_size = rng.choices([1, 2, 3, 4], weights=[0.18, 0.40, 0.30, 0.12], k=1)[0]
            elif tier == "Member":
                pay = rng.choices(payment_methods, weights=[0.35, 0.35, 0.25, 0.05], k=1)[0]
                basket_size = rng.choices([1, 2, 3], weights=[0.35, 0.45, 0.20], k=1)[0]
            else:
                pay = rng.choices(payment_methods[:3], weights=[0.35, 0.40, 0.25], k=1)[0]
                basket_size = rng.choices([1, 2], weights=[0.65, 0.35], k=1)[0]

            tx_rows.append((tx_id, cid, store_id, tx_date.isoformat(), tx_hour, pay))

            # Pick products based on tier affinity
            if tier in ("Gold", "Silver"):
                pool = [101, 102, 103, 104, 201, 202, 203, 204, 301, 302, 303, 304, 401, 402, 501, 502]
            else:
                pool = [101, 202, 301, 401, 402, 403, 404, 501, 502, 503, 504]

            chosen: list[int] = []
            first_pid = rng.choice(pool)
            chosen.append(first_pid)

            # Inject natural basket affinity (45% chance of companion item)
            if basket_size >= 2 and first_pid in bundle_pairs and rng.random() < 0.45:
                chosen.append(bundle_pairs[first_pid])

            while len(chosen) < basket_size:
                pid = rng.choice([p[0] for p in products])
                if pid not in chosen:
                    chosen.append(pid)

            for pid in chosen:
                qty = 1 if rng.random() < 0.82 else 2
                uprice = price_by_id[pid]
                # Gold/Silver get targeted member promos more often
                if tier in ("Gold", "Silver") and rng.random() < 0.28:
                    discount = round(uprice * qty * rng.choice([0.10, 0.15]), 2)
                elif rng.random() < 0.08:
                    discount = round(uprice * qty * 0.10, 2)
                else:
                    discount = 0.0
                item_rows.append((item_id, tx_id, pid, qty, uprice, discount))
                item_id += 1

            tx_id += 1

    conn.executemany("INSERT INTO transactions VALUES (?, ?, ?, ?, ?, ?)", tx_rows)
    conn.executemany("INSERT INTO transaction_items VALUES (?, ?, ?, ?, ?, ?)", item_rows)
    conn.commit()


def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        create_schema(conn)
        seed_data(conn)
        counts = {}
        for table in ("stores", "customers", "products", "transactions", "transaction_items"):
            counts[table] = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"Created {DB_PATH}")
        for table, count in counts.items():
            print(f"  - {table}: {count:,} rows")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
