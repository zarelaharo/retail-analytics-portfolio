# Zarela Haro Flores — Retail & Customer Analytics Portfolio

**MBA | B.Sc. Business Management Engineering | Vancouver, BC**  
[LinkedIn](https://www.linkedin.com/in/julianazarela/) · [Tableau Public](https://public.tableau.com/views/Retail_loyalty/Dashboard1) · [Email](mailto:zarelaharo@gmail.com)

Applied analytics case studies combining **SQL, Python, Tableau, Power BI, and Excel** with firsthand Canadian retail operations and CRM campaign management experience. Each project focuses on measurable commercial decisions: loyalty ROI, gross-margin mix, market-basket bundling, and channel unit economics.

---

## Featured Projects

| Project | Business Focus | Tools & Methods | Status |
| :--- | :--- | :--- | :--- |
| **[01. Vancouver Retail Customer Loyalty & Basket Behavior](01-retail-loyalty-sql-tableau/README.md)** | Loyalty-tier ROI, Private Label vs. National Brand margin mix, market-basket cross-sell bundles, and hourly store staffing optimization across 4 Metro Vancouver locations. | SQL (`SQLite`, CTEs, Window Functions, Self-Joins), Tableau Public, Python (`pandas`) | **Completed** · [Live Tableau Dashboard](https://public.tableau.com/views/Retail_loyalty/Dashboard1) |
| **[02. BC Cannabis Commercial Strategy & Channel Unit Economics](02-cannabis-seed-to-shelf/README.md)** | Vertically integrated BC cannabis commercialization framework comparing BC Direct Delivery vs. BCLDB Central Delivery, excise duty impact, make-vs.-buy processing economics, and launch KPIs. | SQL, Python (`pandas`, `numpy`), Excel Financial Modeling, Tableau Public | **Active Research** *(Regulatory & Channel Benchmarks Published)* |

---

## Core Technical Stack

- **Data Querying & Engineering:** SQL (`SQLite` — multi-table joins, CTEs, `CASE WHEN` segmentation, self-joins, `RANK()` & running-total window functions), Python (`pandas`, reproducible ETL & privacy anonymization)
- **Business Intelligence & Reporting:** Tableau Public, Power BI, Microsoft Excel (PivotTables, lookups, unit-economics modeling), Google Analytics
- **Domain Expertise:** Retail Loyalty & CRM Retention, Merchandising & Category P&L, Basket Affinity Analysis, Inventory & Margin Optimization

---

## Reproducing the Retail Loyalty Analysis Locally

```bash
# Build the relational SQLite database (4 stores, 420 customers, 2,416 visits, 5,593 line items)
python3 01-retail-loyalty-sql-tableau/build_retail_database.py

# Run SQL KPI, margin, cohort, and market-basket analyses
sqlite3 -header -column 01-retail-loyalty-sql-tableau/retail_loyalty.db < 01-retail-loyalty-sql-tableau/01_kpi_and_margin_analysis.sql
sqlite3 -header -column 01-retail-loyalty-sql-tableau/retail_loyalty.db < 01-retail-loyalty-sql-tableau/02_cohort_basket_and_ranking_analysis.sql

# Export Tableau-ready CSVs and run Python validation checks
python3 01-retail-loyalty-sql-tableau/export_for_tableau.py
python3 01-retail-loyalty-sql-tableau/03_python_validation_and_anonymization.py
```
