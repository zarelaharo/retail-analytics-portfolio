# Customer & Retail Data Analyst Portfolio

12-week hands-on portfolio built for **Customer & Retail Data Analyst** roles in Vancouver, BC.

## Portfolio Projects

| # | Folder | Focus | Core Tools | Status |
| :--- | :--- | :--- | :--- | :--- |
| **1** | [`01-retail-loyalty-sql-tableau/`](01-retail-loyalty-sql-tableau/README.md) | Retail Customer Loyalty & Basket Behavior ([Live Dashboard](https://public.tableau.com/views/Retail_loyalty/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)) | SQL (SQLite), Tableau Public, Python | **Completed** |
| **2** | [`02-cannabis-seed-to-shelf/`](02-cannabis-seed-to-shelf/README.md) | Flagship Capstone: BC Vertically Integrated Cannabis Commercial Strategy (4 Workstreams: Direct vs. Central Delivery, Make-vs.-Buy Break-Even, Risk Stress-Test, Launch Roadmap) | SQL, Python (`pandas`, `numpy`), Excel, Tableau Public | In Progress (Weeks 2–8) |
| **3** | `03-rfm-segmentation-ab-test/` | Customer RFM Segmentation & Marketing Promo A/B Test | Python (`pandas`, `scipy`), SQL, Tableau Public | Planned (Weeks 9–10) |
| **Web** | `portfolio-site/` | GitHub Pages Showcase Website | HTML/CSS / GitHub Pages | Planned (Week 11) |

## Quick Local Commands (macOS)

```bash
# Activate Python environment
source .venv/bin/activate

# Rebuild the Week 1 retail practice database
python3 01-retail-loyalty-sql-tableau/setup_practice_db.py

# Open interactive SQLite shell
sqlite3 01-retail-loyalty-sql-tableau/retail_practice.db
```

## Tracker & Checklists
- [12-Week Progress Tracker](00-setup-and-tracker/PROGRESS_TRACKER.md)
- [Cannabis Store Data Discovery & Privacy Checklist](00-setup-and-tracker/cannabis_data_discovery_checklist.md)
