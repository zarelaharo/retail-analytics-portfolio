# Project 1: Vancouver Retail Customer Loyalty & Basket Behavior

**Status:** Completed · **Tools:** SQL (`SQLite`), Tableau Public, Python (data pipeline)  
**Live Interactive Dashboard:** [View on Tableau Public](https://public.tableau.com/views/Retail_loyalty/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

---

## Executive Summary
Analyzed **12 months of retail POS and loyalty transactions** across 4 Vancouver-area pharmacy & beauty stores (**420 customers**, **2,416 visits**, **5,593 line items**, **$100,813 net revenue**) to answer three executive questions:
1. Do loyalty-tier discounts actually pay for themselves?
2. Which product categories and brand types drive true profit vs. vanity volume?
3. What cross-sell bundles and staffing adjustments deliver immediate margin lift?

---

## Key Findings (SQL-Verified)

| Business Area | Key Metric | Insight |
| :--- | :--- | :--- |
| **Loyalty ROI** | **Gold = 11% of shoppers → 36% of revenue** | Gold average basket is **$60.48** (**3x** Guest's **$20.38**); Gold + Silver (33% of shoppers) drive **73% of total sales**. |
| **Private Label Margin** | **68.2% vs. 43.5% margin** | Private Label generates **40% of revenue ($40.6K)** yet delivers **more total gross profit ($27.7K)** than National Brands ($26.2K). |
| **Category Profit Engine** | **Skincare = 6.4x profit of Snacks** | Skincare (1,335 units → **$17,182 profit**) and Wellness (**$14,305 profit**) produce **58% of total store profit**; Pharmacy OTC leads unit traffic (1,379 units). |
| **Retention Opportunity** | **47% Occasional (2–5 visits)** | **197 shoppers** visit 2–5 times/year (average LTV **$240**, top VIP **$1,277**) — prime upgrade target. |
| **Market Basket Bundles** | **Top Pair: Cleanser + Moisturizer (81x)** | Natural 3-step Skincare routine (*Cleanser → Moisturizer → Private Label SPF*, 53x) plus *Vitamin D3 + Omega-3* (78x). |
| **Peak Staffing Window** | **4–7 PM = 38% of daily visits** | Hours 16–18 drive **908 of 2,416 visits** across all 4 locations. |

---

## Top 3 Retail Recommendations
1. **Launch a "3rd-Visit Bonus" Loyalty Push for Occasional & Guest Shoppers:** Convert the 118 Guests (28% of shoppers) and 197 Occasional buyers toward Silver/Gold behavior, where average basket doubles from $20–$30 to $45–$60.
2. **Merchandise Private Label Bundles Around Hero SKUs:** Place high-margin Private Label *SPF 50* directly beside *Barrier Repair Moisturizer* and bundle *Private Label Vitamin D3* with *Omega-3 Fish Oil* to lift profit dollars without cutting margins.
3. **Align Frontline Cashiers to the 4–7 PM Commute Peak:** Shift restocking and breaks outside 4–7 PM (38% of traffic) and protect stock levels on the top 10 Hero SKUs identified via `RANK() OVER (PARTITION BY category)`.

---

## Repository Contents
- [week1_sql_drills.sql](week1_sql_drills.sql) — Core SQL aggregations, filtering, multi-table `JOIN`s, `HAVING`, and category P&L profitability
- [week2_intermediate_analysis.sql](week2_intermediate_analysis.sql) — CTEs, `CASE WHEN` buyer segmentation, Self-`JOIN` market basket pairs, YTD running totals, and `RANK() OVER (PARTITION BY category)` Hero SKUs
- [setup_practice_db.py](setup_practice_db.py) & [export_for_tableau.py](export_for_tableau.py) — Reproducible SQLite database & Tableau CSV export scripts
