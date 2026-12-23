#!/usr/bin/env python3
"""Week 4 Intro to Python (pandas): Exploring, filtering, and anonymizing retail data."""

import pathlib
import pandas as pd

DATA_PATH = pathlib.Path(__file__).resolve().parent / "data" / "retail_loyalty_tableau.csv"
df = pd.read_csv(DATA_PATH)

# Drill 1: Dataset shape & gross profit by category (cross-verified with SQL & Tableau)
print("Rows & columns:", df.shape)
print("\n--- Gross Profit by Category ---")
print(df.groupby("category")["gross_profit"].sum().sort_values(ascending=False))

# Drill 2: Filtering rows — Gold VIP spending by category
gold_df = df[df["loyalty_tier"] == "Gold"]
print("\n--- Gold Tier Net Revenue by Category ---")
print(gold_df.groupby("category")["net_revenue"].sum().sort_values(ascending=False))

# Drill 3: Privacy & Anonymization rehearsal (for real-world retail capstone)
clean_df = df.drop(columns=["store_name", "neighbourhood"])
clean_df["masked_revenue"] = (clean_df["net_revenue"] * 1.25).round(2)
clean_df["masked_profit"] = (clean_df["gross_profit"] * 1.25).round(2)

real_margin = round(df["gross_profit"].sum() * 100 / df["net_revenue"].sum(), 1)
masked_margin = round(clean_df["masked_profit"].sum() * 100 / clean_df["masked_revenue"].sum(), 1)
print(f"\nReal margin %: {real_margin}% | Masked margin %: {masked_margin}% (exact match!)")
