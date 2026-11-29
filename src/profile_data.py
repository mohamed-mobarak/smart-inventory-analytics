import pandas as pd

file_path = r"G:/mob/smart-inventory-project/data/raw/supply_chain_dataset1.csv"

df = pd.read_csv(file_path)

print("=" * 60)
print("GRAIN & REGION ANALYSIS")
print("=" * 60)

# 1. Rows per SKU-Warehouse combination
sku_warehouse_counts = (
    df.groupby(["SKU_ID", "Warehouse_ID"])
    .size()
)

print("\nRows per SKU + Warehouse:")
print(sku_warehouse_counts.describe())

# 2. Rows per SKU-Warehouse-Region combination
sku_warehouse_region_counts = (
    df.groupby(["SKU_ID", "Warehouse_ID", "Region"])
    .size()
)

print("\nRows per SKU + Warehouse + Region:")
print(sku_warehouse_region_counts.describe())

# 3. Number of regions per SKU-Warehouse
regions_per_combination = (
    df.groupby(["SKU_ID", "Warehouse_ID"])["Region"]
    .nunique()
)

print("\nRegions per SKU + Warehouse:")
print(regions_per_combination.value_counts().sort_index())

# 4. Check whether each SKU-Warehouse has exactly 365 rows
print("\nSKU-Warehouse combinations with rows != 365:")
print(
    sku_warehouse_counts[
        sku_warehouse_counts != 365
    ].head(20)
)

# 5. Region distribution
print("\nRegion distribution:")
print(df["Region"].value_counts())

# 6. Region changes over time for one SKU-Warehouse
sample = df[
    (df["SKU_ID"] == "SKU_1") &
    (df["Warehouse_ID"] == "WH_1")
][["Date", "Region"]]

print("\nSKU_1 / WH_1 region timeline:")
print(sample.to_string(index=False))

# 7. Check whether Region affects numerical values
print("\nAverage metrics by Region:")
print(
    df.groupby("Region")[
        [
            "Units_Sold",
            "Inventory_Level",
            "Demand_Forecast",
            "Order_Quantity"
        ]
    ].mean()
)