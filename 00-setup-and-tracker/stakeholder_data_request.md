# Dec 24 Stakeholder Data Request Checklist (4-Workstream Engagement)

Bring this 1-page sheet when gathering files and inputs. **Don't stress if any cost figure isn't finalized yet**—we already built verified BC regulatory & industry benchmarks in `workstream-1-channel-sku/bc_channel_benchmarks.md` to fill any gaps cleanly!

> **Storage Rule:** Save ALL raw files strictly inside `02-cannabis-seed-to-shelf/data/raw/` and real brand decks inside `02-cannabis-seed-to-shelf/private-stakeholder/` (both gitignored—never pushed to GitHub).

---

## 1. TechPOS Retail Store Exports (Workstreams 1 & 4 — Demand & Velocity)
In **TechPOS**: `Menu → Reports` → set Date Range (**6–12 months**) → `View Report` → `Download Report (CSV)`:
- [ ] **Product Sales / Order Details (Must-Have):** SKU, Product Name, Category, Brand/Supplier, Weight/Format, THC/CBD (if included), Qty Sold, Gross Sales, Discounts, Net Sales, COGS, Refunds
- [ ] **Member Transaction Details (High Value):** Customer/Member ID *(will be hashed)*, Visit Date, Spend, Frequency
- [ ] **Inventory / Stock Report (Bonus):** On-hand qty, out-of-stock items, slow-moving aged SKUs

## 2. Candidate SKU Lineup (Workstream 1 — Direct vs. Central Delivery)
Ask the stakeholder for their **current registered DD SKU** + **3–6 proposed upcoming SKUs**:
- [ ] Product Format *(Dried Flower 3.5g / 7g / 14g / 28g, Pre-Rolls, Infused Pre-Rolls, Vape, Edible, etc.)*
- [ ] Target THC Potency Tier & Pack Size
- [ ] Target Retail Shelf Price (`$`) or Target Wholesale Price (`$`)
- [ ] Estimated Annual Cultivation Volume *(confirming under 3,000 kg BC Direct Delivery cap)*

## 3. Third-Party vs. In-House Processing Costs (Workstream 2 — Make-vs.-Buy)
*Collect whatever invoices/quotes exist; we will benchmark the rest clearly as `[Assumption]`:*
- [ ] **Current 3rd-Party Processor (Buy):** Tolling / co-packing fee per unit or per gram, minimum batch size (MOQ), shipping/freight to & from processor, current lead time (weeks)
- [ ] **Proposed In-House Variable Costs (Make):** Packaging (jar/pouch/tube/label/carton per unit), excise stamp handling, per-batch Lab Testing/QA (`$` per lot + typical lot size in units), direct packaging labour (`$/hr` & units/hr), outbound freight per case
- [ ] **Proposed In-House Fixed Overhead (Make):** Monthly facility/rent allocation, processing equipment lease/capex amortization, QA/compliance & Health Canada/BCLDB licensing overhead, dedicated processing staff salaries

## 4. Transition & Risk Check (Workstream 3)
Ask leadership:
- [ ] How many weeks does a **SKU transfer / re-registration** with BCLDB typically take for your team?
- [ ] What **harvest-to-packaged trim/waste %** do you typically see today?
- [ ] How many weeks of **safety-stock buffer** do you want before switching a live SKU in-house?

## 5. Portfolio Anonymization Sign-Off
- [ ] Confirm permission to include a **fully anonymized, brand-free, financially scaled** version of your models and dashboard in your public Data Analyst portfolio (while keeping real brand names and actual numbers 100% private for the business).
