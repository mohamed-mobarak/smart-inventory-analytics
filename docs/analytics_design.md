# Analytics Design

## SQL Layer

The SQL layer is responsible for:

- Data preparation
- Joins between fact and dimensions
- Row-level business calculations
- Monthly aggregations
- Warehouse-level aggregations
- SKU-level aggregations
- Supplier-level aggregations

## Power BI / DAX Layer

The Power BI layer is responsible for:

- Interactive KPIs
- Filter-aware calculations
- Time intelligence
- Ratios and percentages
- Dashboard-specific calculations
- Management-level metrics

---

## KPI Classification

| KPI | Layer | Reason |
|---|---|---|
| Inventory Value | SQL | Row-level calculation |
| Sales Value | SQL | Row-level calculation |
| Gross Profit | SQL | Row-level calculation |
| Forecast Error | SQL | Row-level calculation |
| Absolute Forecast Error | SQL | Row-level calculation |
| Reorder Risk Flag | SQL | Row-level business rule |
| Days of Supply | SQL | Row-level calculation |
| Total Units Sold | DAX | Aggregation |
| Total Inventory Units | DAX | Aggregation |
| Total Sales Value | DAX | Aggregation |
| Total Gross Profit | DAX | Aggregation |
| Reorder Risk Rate | DAX | Ratio |
| Forecast Accuracy | DAX | Ratio |
| Gross Margin % | DAX | Ratio |
| Inventory Share % | DAX | Percentage |
| Monthly Growth % | DAX | Time intelligence |
| Inventory Turnover | DAX | Period-level ratio |