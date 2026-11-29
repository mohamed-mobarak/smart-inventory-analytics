# Smart Inventory & Replenishment Intelligence Platform

## Star Schema

### Fact Table

fact_inventory_daily

Grain:
One row per SKU + Warehouse + Day

Columns:

- date_key
- sku_key
- warehouse_key
- supplier_key
- region
- units_sold
- inventory_level
- supplier_lead_time_days
- reorder_point
- order_quantity
- unit_cost
- unit_price
- promotion_flag
- stockout_flag
- demand_forecast


### Dimension Tables

#### dim_date

- date_key
- date
- day
- month
- month_name
- quarter
- year
- week_number
- day_of_week
- day_name


#### dim_sku

- sku_key
- sku_id


#### dim_warehouse

- warehouse_key
- warehouse_id


#### dim_supplier

- supplier_key
- supplier_id


## Relationships

dim_date
    |
    |
fact_inventory_daily
    |-------- dim_sku
    |
    |-------- dim_warehouse
    |
    |-------- dim_supplier