# Cannabis Retail + Producer: Data Discovery & Privacy Checklist

Bring this short checklist when you speak with the store owner/manager during **Weeks 1–2**. You don't need everything—even **6–12 months of POS line-item sales + product catalog** is enough for a killer capstone!

---

## 1. Quick System Discovery (Updated!)
- **Retail POS System:** **TechPOS** *(Canadian cannabis POS — supports direct CSV exports via `Menu → Reports → View Report → Download Report`!)*
- **Target TechPOS CSV Exports (6–12 months):**
  1. **Product Sales / Order Details** (line items: SKU, category, brand/supplier, qty, price, discount, COGS, refunds)
  2. **Member Transaction Details** (loyalty/repeat visits — *names/phones/emails will be stripped/hashed locally!*)
  3. **Inventory / Stock Report** (on-hand qty, strains, THC/CBD potency, out-of-stock SKUs)
- **Cultivation / In-House Flag:** Ask which **Brand / Supplier name** in TechPOS identifies their **in-house grown** products!
- **Date Range Available:** `________` to `________` *(6–18 months is ideal)*

## 2. Dream Export Tables (Check what's possible)
- [ ] **Sales Line Items (Must-Have):** `transaction_id`, `date_time`, `product_sku` / `product_name`, `category` (Flower, Pre-roll, Edible, Vape, etc.), `qty_sold`, `unit_price`, `discount`, `net_sales`, `cost_of_goods` (COGS), `customer_id` (or loyalty member number — *will be hashed/anonymized!*)
- [ ] **Product / Cultivation Flag (High Value):** Which SKUs are **in-house grown** vs. third-party wholesale? Optional: `harvest_batch`, `yield_grams`, `cost_per_gram`.
- [ ] **Inventory / Stock Snapshots (Bonus):** Daily/weekly on-hand quantities or out-of-stock dates.
- [ ] **Staffing / Store Hours (Bonus):** Hourly headcount or shift schedule (no employee names!).

## 3. Top 3 Owner Questions (Ask the Owner!)
Ask: *"If I could answer 2–3 questions with your numbers to help you make more profit or save time, what would you want to know?"*
1. `__________________________________________________________________`
2. `__________________________________________________________________`
3. `__________________________________________________________________`

## 4. Mandatory Privacy & Permission Sign-Off
Before exporting any file:
- [ ] Owner verbally/written approves using **anonymized, non-identifiable** patterns in your portfolio.
- [ ] **Zero PII:** Customer names, emails, phone numbers, and IDs are excluded at export (or immediately hashed/dropped by our local script).
- [ ] **Financial Masking Choice:** Ask the owner:
  - *Option A:* Keep real dollar scales, hide store name ("BC Craft Cannabis Producer & Retailer").
  - *Option B (Safest):* Hide store name **AND** multiply all dollar amounts by a secret constant (e.g., `× 1.37`) so margins, % growth, and customer patterns stay 100% real while actual store revenue stays strictly confidential.

> **Storage Rule:** Save raw exports ONLY in `02-cannabis-seed-to-shelf/data/raw/` (already gitignored—never upload raw files to GitHub!).
