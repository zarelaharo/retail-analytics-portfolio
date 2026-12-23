# BC Cannabis Channel & Processing Benchmark Assumptions

Verified BC regulatory rules + industry benchmark ranges used for **Workstreams 1–3** wherever internal stakeholder figures are pending. *(Always tag benchmark rows as `[BC Rule]` or `[Industry Benchmark]` and swap in actuals as soon as confirmed!)*

---

## 1. BC Direct Delivery (DD) vs. BC Central Delivery (BCLDB)

| Dimension | BC Direct Delivery (DD) | BC Central Delivery (BCLDB) |
| :--- | :--- | :--- |
| **Eligibility** | BC-based LPs/processors producing **≤ 3,000 kg/yr** dried equivalent `[BC Rule]` | Open to licensed producers meeting BCLDB supply & EDI/ASN standards `[BC Rule]` |
| **BCLDB Wholesale Markup** | **15%** on landed cost — billed to retailer & remitted monthly (within 15 days of month-end) `[BC Rule]` | **15%** on landed cost applied by BCLDB warehouse `[BC Rule]` |
| **Logistics & Fulfillment** | **Producer pays 100%** of warehousing, B2B invoicing, pick/pack, and direct store shipping `[BC Rule]` | Producer ships bulk pallets to **BCLDB Lower Mainland DC**; BCLDB handles store delivery `[BC Rule]` |
| **Order Minimums (MOQ)** | **Flexible** — negotiated directly with each retail store (ideal for craft/small-batch tests) `[BC Rule]` | Driven by **BCLDB demand-forecast POs** & strict master-case configurations `[BC Rule]` |
| **Retail Reach** | Private BC retailers only (manual B2B sales effort, high store relationship control) | All BC private retailers **plus** government **BC Cannabis Stores (BCCS)** |
| **Best SKU Fit** | Craft/limited-drop 3.5g–7g flower, high-margin specialty pre-rolls, brand-builder SKUs, rapid market testing | Proven high-velocity core SKUs, multi-packs, value/oz formats requiring province-wide distribution |

---

## 2. Federal + BC Cannabis Excise Duty Rates (`Excise Act, 2001`)

| Product Category | Combined Federal + BC Excise Rate `[BC Rule]` | Strategic Unit-Economics Impact |
| :--- | :--- | :--- |
| **Dried Flower & Non-Infused Pre-Rolls** | **Higher of `$1.00 / gram` OR `10%` of producer selling price** (`$0.25` Fed + `$0.75` BC; BC PST/GST adjustment = `0%`) | Flat `$1/g` floor crushes low-price bulk bags (e.g., 28g bag pays **$28.00** excise regardless of price!), favoring higher `$/g` craft 3.5g/7g and premium pre-rolls. |
| **Extracts, Vapes, Infused Pre-Rolls, Edibles, Topicals** | **Flat `$0.01 per mg` of total declared THC** (`$0.0025` Fed + `$0.0075` BC; no ad valorem %) | 10mg edible = only **$0.10** excise (huge margin headroom); 1g 85% THC vape (850mg) = **$8.50** excise. |

*(Note: Retail consumers also pay 5% GST + 7% BC PST at checkout, plus applicable Container Recycling Fees.)*

---

## 3. Industry Benchmark Ranges (Use Only Until Stakeholder Actuals Arrive)

| Cost / Margin Line Item | Typical BC Craft Benchmark Range `[Industry Benchmark]` | Modeling Notes |
| :--- | :--- | :--- |
| **Retail Store Gross Margin (BC Private)** | `28% – 38%` (typical target `~33%`) | Verify directly from your **TechPOS** store CSVs! |
| **3rd-Party Co-Packing / Tolling Fee** | Flower/Pre-roll: `$1.00 – $2.50 / unit` (or `$0.40 – $0.90 / g`) | Higher for multi-pack pre-rolls or infused SKUs |
| **Packaging & Labels (Child-Resistant)** | `$0.45 – $1.25 / unit` (pouch lowest; glass jar highest) | Strong volume discount above 10,000 units |
| **Health Canada Lab Testing & QA** | `$1,200 – $2,500 / lot` | Amortized per unit = `Lot Test Cost ÷ Units in Lot` (small lots hurt unit margin!) |
| **Direct Delivery Outbound Freight** | `4% – 8%` of wholesale (or `$15 – $35 / store drop`) | Lower in Metro Vancouver; higher for Interior/Island |
| **Central Delivery Pallet Freight** | `1.5% – 3.5%` of wholesale | Bulk pallet shipment to Lower Mainland DC |
| **Trim / Packaging Yield Loss (Waste)** | `5% – 12%` (Base Case `8%`) | Key variable to stress-test in Workstream 3! |
| **SKU Re-Registration / Transfer Lead Time** | `6 – 12 weeks` | Drives required safety-stock buffer before switching in-house |
