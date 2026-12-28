# Vancouver Retail Customer Loyalty & Basket Behavior

**Author:** Zarela Haro Flores · **Tools:** SQL (`SQLite`), Tableau Public, Python (`pandas`)  
**Live Interactive Dashboard:** [View on Tableau Public](https://public.tableau.com/views/Retail_loyalty/Dashboard1)

---

## Executive Summary
Analyzed **12 months of retail POS and loyalty transactions** across 4 Metro Vancouver pharmacy & beauty locations (**420 customers**, **2,416 visits**, **5,593 line items**, **$100,813 net revenue**) to answer three commercial questions:
1. Do loyalty-tier discounts generate incremental basket value and positive ROI?
2. Which product categories and brand tiers drive true gross profit dollars versus high-volume traffic?
3. What cross-sell bundles and hourly staffing adjustments unlock immediate store margin lift?

---

## Key Findings (SQL-Verified)

| Business Area | Key Metric | Commercial Insight |
| :--- | :--- | :--- |
| **Loyalty ROI** | **Gold = 11% of shoppers → 36% of revenue** | Gold average basket is **$60.48** (**3x** Guest's **$20.38**); Gold + Silver (33% of shoppers) drive **73% of total sales**. |
| **Private Label Margin** | **68.2% vs. 43.5% gross margin** | Private Label generates **40% of revenue ($40.6K)** yet delivers **more total gross profit ($27.7K)** than National Brands ($26.2K). |
| **Category Profit Engine** | **Skincare = 6.4x profit of Snacks** | Skincare (1,335 units → **$17,182 profit**) and Wellness (**$14,305 profit**) produce **58% of total store profit**; Pharmacy OTC leads unit traffic (1,379 units). |
| **Retention Opportunity** | **47% Occasional (2–5 visits)** | **197 shoppers** visit 2–5 times/year (average LTV **$240**, top VIP **$1,277**) — the highest-ROI tier-upgrade cohort. |
| **Market Basket Bundles** | **Top Pair: Cleanser + Moisturizer (81x)** | Natural 3-step Skincare routine (*Cleanser → Moisturizer → Private Label SPF*, 53x) plus *Vitamin D3 + Omega-3* (78x). |
| **Peak Staffing Window** | **4–7 PM = 38% of daily visits** | Hours 16–18 drive **908 of 2,416 visits** across all 4 locations. |

---

## Strategic Retail Recommendations
1. **Launch a "3rd-Visit Bonus" Loyalty Push for Occasional & Guest Shoppers:** Target the 118 Guests (28% of shoppers) and 197 Occasional buyers with a points/offer trigger toward Silver/Gold tiers, where average basket doubles from $20–$30 to $45–$60.
2. **Merchandise Private Label Bundles Around Hero SKUs:** Cross-merchandise high-margin Private Label *SPF 50* directly beside *Barrier Repair Moisturizer* and bundle *Private Label Vitamin D3* with *Omega-3 Fish Oil* to expand gross profit dollars without eroding price integrity.
3. **Align Frontline Scheduling to the 4–7 PM Commute Peak:** Shift replenishment and administrative tasks outside the 4–7 PM rush (38% of daily transactions) and maintain safety stock on the top Hero SKUs identified via `RANK() OVER (PARTITION BY category)`.

---

## Methodology & Repository Structure

| File | Description |
| :--- | :--- |
| [build_retail_database.py](build_retail_database.py) | Builds the normalized 5-table relational SQLite schema (`stores`, `customers`, `products`, `transactions`, `transaction_items`) using a deterministic seed for full reproducibility. |
| [01_kpi_and_margin_analysis.sql](01_kpi_and_margin_analysis.sql) | Core SQL aggregations, multi-table `JOIN`s, `HAVING` VIP segmentation, store performance, peak-hour traffic, and category P&L gross-margin analysis. |
| [02_cohort_basket_and_ranking_analysis.sql](02_cohort_basket_and_ranking_analysis.sql) | Advanced SQL using CTEs, `CASE WHEN` repeat-buyer cohorts, self-`JOIN` market-basket product pairs, YTD running revenue totals, and `RANK() OVER (PARTITION BY category)` Hero SKU ranking. |
| [export_for_tableau.py](export_for_tableau.py) | Extracts joined transaction-level and market-basket CSV datasets into `data/` for Tableau Public visualization. |
| [03_python_validation_and_anonymization.py](03_python_validation_and_anonymization.py) | Cross-validates SQL & Tableau profitability metrics in `pandas` and demonstrates ratio-preserving revenue masking for confidential retail datasets. |
| `data/` | Clean Tableau-ready CSV exports (`retail_loyalty_tableau.csv` and `market_basket_pairs.csv`). |
