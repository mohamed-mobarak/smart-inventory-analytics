# Smart Inventory & Replenishment Intelligence Platform: Documentation

> Synthetic dataset. Nothing here represents real company performance.

## 1. What was delivered
A PBIP project (`smart-inventory.pbip`) with the original semantic model preserved and extended, and a four-page report at 1920x1080 sharing one visual system (deep navy `#142B4A` header band, primary blue `#2878C8`, teal for positive, amber for warning, red for critical risk, light `#F3F6FA` canvas, white cards with subtle borders and shadow).

**Not yet verified in Power BI Desktop.** The files were generated and checked in code (valid JSON, every field reference resolves to an existing measure/column, no overlapping visuals). They have not been opened or rendered. See section 7 for the items that need your eyes.

## 2. Pages
| Page | Purpose | Contents |
|---|---|---|
| Executive Overview | 10-second business position | 6 KPI cards, monthly sales trend, sales and gross profit by warehouse, reorder-risk rate by warehouse, 4 live "Key Business Observations" cards |
| Inventory Health & Risk | Inventory quality and capital | 6 KPI cards, daily inventory value and unit trends, inventory value by warehouse, at-risk positions by warehouse, risk-class distribution, top-10 reorder shortfall SKUs, 10 lowest days-of-supply SKUs, detail table with risk colouring |
| Warehouse Performance | Compare warehouses | 6 KPI cards, sales ranking, gross profit, margin %, inventory value, risk rate, monthly sales heatmap, 9-metric performance matrix, monthly performance table with MoM changes |
| Procurement & Suppliers | Supplier exposure and lead time | 6 KPI cards, supplier sales, gross profit, lead time, inventory exposure, SKU coverage, scope note, performance matrix |

Every page has: date range, warehouse, supplier and SKU slicers (synced across pages), a Reset filters button, page navigation, and a latest-snapshot date card. Cross-filtering is on by default; most bar charts carry extra tooltip measures.

## 3. Changes to the existing model
Original measures, relationships and tables are preserved. Only these were changed or added:
1. **Format strings only** on existing measures: Total Sales Value, Total Gross Profit, Total Inventory Value and the other value measures use `#,0` (no currency symbol), Forecast MAE `0.00`, Gross Margin % `0.00%`. DAX of the KPI measures is untouched. The source has no currency, so none is shown anywhere; cards and axes use compact units (for example 33.4M).
2. **New calculated column** `fact_inventory_daily[risk_class]` (analytical, see section 4).
3. **New calculated table** `Risk Class` (4 rows) used only as an axis for the risk-distribution chart. It has no relationships.
4. **34 new measures** on `dim_date` (listed in section 5), grouped in display folders.
5. Removed `.pbi/cache.abf` (stale cache). Power BI will ask you to refresh on open; your MySQL source must be reachable.
6. Report: page 1 was rebuilt in place (same page ID), pages 2-4 added.

Existing measures noted but not changed: `Total Inventory Value` already correctly returns the latest snapshot in the selected range (it is therefore flat if placed on a date axis, so trends use the new `Inventory Value (Period End)`). `Total Inventory Units` sums every daily snapshot, so it is not used on any card. `Reorder Risk Rate` is a share of all SKU-day records in the period, labelled "(period)"; page 2 adds latest-snapshot versions.

## 4. KPI logic and risk classes
- **Current inventory** = latest date inside the date selection, never a sum of snapshots.
- **Forecast accuracy** = 1 - total absolute error / total actual units (volume-weighted). Row-level percentages are never averaged. MAE, RMSE and bias % are also provided.
- **Inventory turnover** = period COGS / average daily inventory value over the same period (not annualised).
- **Days of supply** = latest inventory units / latest daily forecast demand (aggregate ratio).
- **Risk class** (analytical, not source-provided):
  - Critical: inventory <= reorder point AND days of supply < supplier lead time (a derived stockout-risk indicator)
  - High: inventory <= reorder point
  - Medium: inventory <= 1.25 x reorder point
  - Healthy: otherwise
  The 1.25 buffer and the lead-time comparison are my chosen thresholds: adjust them in the `risk_class` column if you prefer others.
- **Stockout_Flag** is all zero, so no historical stockout KPI or trend is shown.
- **Region** is not used anywhere.

## 5. New measures
| Measure | Folder | Purpose |
|---|---|---|
| Latest Snapshot Date | 1 Inventory Snapshot | Latest date inside the current date selection; all 'current' inventory measures use it. |
| Current Inventory Units | 1 Inventory Snapshot | Units on hand at the latest snapshot in the selected range (not a sum of daily snapshots). |
| Inventory Value (Period End) | 1 Inventory Snapshot | Inventory value at the last date of the current axis context (day or month). Use on trend visuals. |
| Inventory Units (Period End) | 1 Inventory Snapshot | Inventory units at the last date of the current axis context. Use on trend visuals. |
| Avg Inventory Value | 1 Inventory Snapshot | Average of daily inventory value snapshots across the selected period. |
| Total COGS | 1 Inventory Snapshot | Units Sold x Unit Cost for the selected period. |
| Inventory Turnover | 1 Inventory Snapshot | Period COGS / average daily inventory value over the same period (not annualised). |
| Reorder Point (Latest) | 2 Risk | Reorder point at the latest snapshot. |
| Forecast Demand (Latest) | 2 Risk | Forecast daily demand at the latest snapshot. |
| Days of Supply | 2 Risk | Latest inventory units / latest daily forecast demand (aggregate ratio, not an average of row ratios). |
| Current Positions | 2 Risk | SKU-warehouse positions at the latest snapshot. |
| Current At-Risk Positions | 2 Risk | SKU-warehouse positions at or below reorder point at the latest snapshot (Critical + High). |
| Current Reorder Risk Rate | 2 Risk | Share of positions at or below reorder point at the latest snapshot. |
| SKUs at Reorder Risk (Latest) | 2 Risk | Distinct SKUs with at least one warehouse at or below reorder point at the latest snapshot. |
| Reorder Shortfall Units | 2 Risk | Units needed to bring every position back to its reorder point at the latest snapshot. |
| Shortfall Units (Top 10 SKUs) | 2 Risk | Reorder shortfall shown only for the 10 SKUs with the largest shortfall (blank hides the rest). |
| Days of Supply (Lowest 10 SKUs) | 2 Risk | Days of supply shown only for the 10 SKUs with the lowest coverage. |
| Risk Class (Latest) | 2 Risk | Analytical risk class of the selected SKU-warehouse position at the latest snapshot. |
| Positions by Risk Class | 2 Risk | Count of SKU-warehouse positions in each risk class at the latest snapshot. |
| Risk Color | 2 Risk | Hex colour driving conditional formatting by risk class. |
| Forecast Accuracy | 3 Forecast | 1 - WAPE: total absolute error / total actual units (volume-weighted, avoids averaging row percentages). |
| Forecast Bias % | 3 Forecast | (Forecast - Actual) / Actual. Positive = over-forecast, negative = under-forecast. |
| Forecast RMSE | 3 Forecast | Root mean squared error of daily forecast vs actual units; penalises large misses. |
| Avg Lead Time (Days) | 4 Supplier | Average of the supplier_lead_time_days attribute. Not a measure of delivery performance. |
| SKU Count | 4 Supplier | Distinct SKUs in the current filter context. |
| Supplier Count | 4 Supplier | Distinct suppliers in the current filter context. |
| Sales Contribution % | 4 Supplier | Share of selected sales value contributed by the current supplier(s). |
| Sales Growth % (MoM) | 5 Growth | Change vs the previous month. Use with month on the axis/rows. |
| Gross Profit Growth % (MoM) | 5 Growth | Change vs the previous month. Use with month on the axis/rows. |
| Inventory Value Change % (MoM) | 5 Growth | Month-end inventory value vs previous month-end. |
| Insight: Sales Leader | 6 Insights | Dynamic text: warehouse with the highest sales value and its share. |
| Insight: Highest Reorder Risk | 6 Insights | Dynamic text: warehouse with the highest share of records at or below reorder point. |
| Insight: Lowest Gross Margin | 6 Insights | Dynamic text: warehouse with the lowest gross margin percentage. |
| Insight: Current Risk Position | 6 Insights | Dynamic text: latest-snapshot reorder risk summary. |

## 6. Assumptions and limitations
- The dataset specifies no currency, so no currency symbol is used anywhere. Monetary measures are labelled by name only (Sales Value, Inventory Value).
- No supplier on-time delivery, fill rate or reliability metrics exist or are claimed. Lead time is a planning attribute.
- Risk thresholds are analytical choices. Treat "Critical" as a prioritisation signal, not an observed stockout.
- Month-over-month growth is only meaningful with month on rows/axis; the last month (Dec 1-30) is partial.
- Drill-through pages and custom tooltip pages were not built; default tooltips with added measures are used.
- Business insights: the four cards on page 1 are computed live from the data. No static narrative is included because the data could not be queried here.

## 7. Quality assurance checklist
Checked in code:
- [x] Four pages exist and are ordered; page 1 keeps its original ID
- [x] All 182 measure/column references resolve to model objects
- [x] No overlapping visuals on any page; consistent 16:9 canvas and spacing
- [x] No stockout KPI, no delivery metric, no Warehouse-Region link
- [x] Current-inventory measures use the latest snapshot; trends use period-end snapshots

Needs your check in Power BI Desktop (not verifiable here):
- [ ] Project opens without errors; refresh completes
- [ ] New measures show sensible values (sales and margin unchanged vs before; inventory value equals the old card)
- [ ] `Risk Class` table and `risk_class` column load; distribution chart and detail table show colours
- [ ] Reset filters button clears slicers (set action to "Clear all slicers" manually if not)
- [ ] Page navigator styling, heatmap shading and slicer sync work as intended
- [ ] Visuals render with no overflow at 1920x1080; adjust fonts if any title truncates

## 8. Final design pass
- Currency symbol removed from 6 measure format strings and 2 chart axis titles; values and DAX unchanged.
- Navy header band, white KPI cards with accent value colours (blue primary, teal positive, red risk), light-blue observation cards, alternating table rows, risk-rate and days-of-supply conditional shading, restyled slicers, navigation and Reset button.
- Business observation measures (`Insight: Sales Leader`, `Insight: Highest Reorder Risk`, `Insight: Lowest Gross Margin`) now return a neutral message when only one warehouse has data in the current filter, and note "(among N selected warehouses)" when the selection is a subset.
- `Risk Color` constants moved to the report palette; new helper measure `Risk Font Color` keeps text readable on risk cells.
- Background refinement: deeper slate canvas (#E1E9F2), tinted chart containers (#EDF3F9) with light-blue title strips, white cards and tables with alternating rows, light-slate table headers, and grouped panels behind each KPI row and the page 1 observations.
