# Sales Data Analysis

End-to-end Python pipeline that takes a raw sales CSV (`210` rows, `6` columns), cleans data-quality issues, engineers revenue features, and exports three trend charts.

## Key Metrics (Sample Run)
- **Records Cleaned:** `210` raw → `200` clean rows (`8` columns after feature engineering)
- **Total Revenue:** `$121,022.25`
- **Average Order Value:** `$605.11`
- **Top Category:** `Electronics`

## Cleaning & Feature Engineering
- Deduplicated repeated order records.
- Standardized `Category` casing/whitespace and imputed missing values (`Unknown` for category, median for `Quantity`).
- Filtered out non-positive/erroneous `Unit_Price` entries.
- Parsed `Order_Date`, extracted `Month`, and computed `Total_Sales`.

## Outputs
- `sales_raw.csv` & `sales_cleaned.csv`
- `1_monthly_sales_trend.png`
- `2_revenue_by_category.png`
- `3_revenue_by_region.png`

## How to Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install pandas numpy matplotlib seaborn
python sales_analysis.py

### Quick Client-Facing Polish
* **Short case-study blurb (Upwork/LinkedIn):** *"Built a reproducible Python (`pandas`, `matplotlib`, `seaborn`) sales-cleaning and reporting workflow that cut 10 duplicate/invalid rows, engineered monthly revenue metrics, and generated executive trend charts."*
* **One honest caveat to keep:** Note that the current dataset is synthetic (`sales_raw.csv`), so clients know you built the pipeline—and can easily swap in their export.

**The Nudge:** Commit `sales_analysis.py`, `README.md`, `.gitignore`, the CSVs, and the three PNGs, then share a real client-style CSV if you want me to adapt the script's column mapping.
