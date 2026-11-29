# Smart Inventory & Replenishment Intelligence Platform

## KPI Definitions

### 1. Inventory Value

Definition:
The estimated value of inventory currently held.

Formula:

Inventory Level × Unit Cost


### 2. Sales Value

Definition:
The estimated sales value generated from units sold.

Formula:

Units Sold × Unit Price


### 3. Gross Profit

Definition:
The estimated gross profit generated from sold units.

Formula:

Units Sold × (Unit Price - Unit Cost)


### 4. Days of Supply

Definition:
Estimated number of days the current inventory can cover based on forecasted demand.

Formula:

Inventory Level ÷ Demand Forecast


### 5. Reorder Risk

Definition:
Indicates whether inventory is at or below the defined reorder point.

Formula:

Inventory Level <= Reorder Point


### 6. Forecast Error

Definition:
Difference between forecasted demand and actual units sold.

Formula:

Demand Forecast - Units Sold


### 7. Absolute Forecast Error

Definition:
Absolute difference between forecasted demand and actual units sold.

Formula:

ABS(Demand Forecast - Units Sold)


### 8. Forecast Accuracy

Definition:
Measures how close the demand forecast is to actual demand.

Formula:

1 - (Absolute Forecast Error ÷ Actual Demand)


### 9. Inventory Turnover

Definition:
Measures how frequently inventory is consumed or sold over a period.

Conceptual Formula:

Cost of Goods Sold ÷ Average Inventory Value


### 10. Stockout Risk

Definition:
Indicates potential risk of running out of inventory based on current inventory, demand, and replenishment conditions.

Potential Inputs:

- Inventory Level
- Demand Forecast
- Reorder Point
- Supplier Lead Time
- Days of Supply