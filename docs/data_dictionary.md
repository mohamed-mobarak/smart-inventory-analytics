# Smart Inventory & Replenishment Intelligence Platform

## Dataset Grain

One row represents the daily inventory snapshot for a specific:

SKU + Warehouse + Date

---

## Data Dictionary

| Column | Description | Data Type | Role |
|---|---|---|---|
| Date | Daily snapshot date | DATE | Dimension |
| SKU_ID | Unique product identifier | VARCHAR | Dimension |
| Warehouse_ID | Warehouse identifier | VARCHAR | Dimension |
| Supplier_ID | Supplier serving the SKU at the warehouse | VARCHAR | Dimension |
| Region | Region recorded for the daily observation | VARCHAR | Attribute |
| Units_Sold | Units sold during the day | INT | Measure |
| Inventory_Level | Inventory available in the warehouse | INT | Measure |
| Supplier_Lead_Time_Days | Supplier lead time in days | INT | Measure |
| Reorder_Point | Inventory threshold used for replenishment logic | INT | Measure |
| Order_Quantity | Quantity associated with the daily inventory record | INT | Measure |
| Unit_Cost | Cost per unit | DECIMAL | Measure |
| Unit_Price | Selling price per unit | DECIMAL | Measure |
| Promotion_Flag | Indicates whether a promotion was active | INT | Attribute |
| Stockout_Flag | Historical stockout indicator | INT | Attribute |
| Demand_Forecast | Forecasted demand for the day | DECIMAL | Measure |