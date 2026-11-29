import pandas as pd
import mysql.connector
import os
from dotenv import load_dotenv

FILE_PATH = r"G:/mob/smart-inventory-project/data/raw/supply_chain_dataset1.csv"

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT")),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
}

BATCH_SIZE = 5000


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def load_fact_table():
    df = pd.read_csv(FILE_PATH)

    connection = get_connection()
    cursor = connection.cursor()

    # Convert date to date_key
    df["Date"] = pd.to_datetime(df["Date"])
    df["date_key"] = df["Date"].dt.strftime("%Y%m%d").astype(int)

    # Load dimension keys
    sku_map = {}
    cursor.execute("SELECT sku_key, sku_id FROM dim_sku")

    for sku_key, sku_id in cursor.fetchall():
        sku_map[sku_id] = sku_key

    warehouse_map = {}
    cursor.execute("SELECT warehouse_key, warehouse_id FROM dim_warehouse")

    for warehouse_key, warehouse_id in cursor.fetchall():
        warehouse_map[warehouse_id] = warehouse_key

    supplier_map = {}
    cursor.execute("SELECT supplier_key, supplier_id FROM dim_supplier")

    for supplier_key, supplier_id in cursor.fetchall():
        supplier_map[supplier_id] = supplier_key

    # Replace business IDs with dimension keys
    df["sku_key"] = df["SKU_ID"].map(sku_map)
    df["warehouse_key"] = df["Warehouse_ID"].map(warehouse_map)
    df["supplier_key"] = df["Supplier_ID"].map(supplier_map)

    # Prepare fact rows
    fact_columns = [
        "date_key",
        "sku_key",
        "warehouse_key",
        "supplier_key",
        "Region",
        "Units_Sold",
        "Inventory_Level",
        "Supplier_Lead_Time_Days",
        "Reorder_Point",
        "Order_Quantity",
        "Unit_Cost",
        "Unit_Price",
        "Promotion_Flag",
        "Stockout_Flag",
        "Demand_Forecast",
    ]

    fact_df = df[fact_columns].copy()

    fact_df = fact_df.rename(
        columns={
            "Region": "region",
            "Units_Sold": "units_sold",
            "Inventory_Level": "inventory_level",
            "Supplier_Lead_Time_Days": "supplier_lead_time_days",
            "Reorder_Point": "reorder_point",
            "Order_Quantity": "order_quantity",
            "Unit_Cost": "unit_cost",
            "Unit_Price": "unit_price",
            "Promotion_Flag": "promotion_flag",
            "Stockout_Flag": "stockout_flag",
            "Demand_Forecast": "demand_forecast",
        }
    )

    insert_query = """
        INSERT INTO fact_inventory_daily
        (
            date_key,
            sku_key,
            warehouse_key,
            supplier_key,
            region,
            units_sold,
            inventory_level,
            supplier_lead_time_days,
            reorder_point,
            order_quantity,
            unit_cost,
            unit_price,
            promotion_flag,
            stockout_flag,
            demand_forecast
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """

    rows = list(fact_df.itertuples(index=False, name=None))

    total_rows = len(rows)

    for start in range(0, total_rows, BATCH_SIZE):
        batch = rows[start:start + BATCH_SIZE]

        cursor.executemany(insert_query, batch)
        connection.commit()

        loaded = min(start + BATCH_SIZE, total_rows)

        print(f"Loaded {loaded:,} / {total_rows:,} rows")

    cursor.close()
    connection.close()

    print("Fact table loaded successfully.")


if __name__ == "__main__":
    load_fact_table()