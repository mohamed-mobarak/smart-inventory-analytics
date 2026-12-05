# Smart Inventory & Replenishment Intelligence Platform

An end-to-end inventory analytics and replenishment intelligence solution built using **Python, MySQL, and Power BI**.

The project transforms daily inventory and supply chain data into actionable insights, helping businesses monitor inventory health, identify replenishment risks, evaluate warehouse performance, and analyze supplier performance.

---

## Project Overview

Inventory management requires balancing product availability with efficient stock levels. This project provides an analytics platform to monitor inventory performance and highlight potential replenishment risks across multiple warehouses and SKUs.

The solution follows an end-to-end data workflow:

1. **Data Profiling:** Explore and validate the raw supply chain dataset.
2. **Data Engineering:** Load structured data into MySQL using Python.
3. **Data Modeling:** Organize the data into a dimensional star schema.
4. **Analytics:** Create SQL views and business KPIs.
5. **Visualization:** Build an interactive Power BI dashboard for business analysis.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data profiling and ETL |
| MySQL | Data storage and analytical views |
| Power BI | Data modeling, DAX measures, and dashboards |
| SQL | Data transformation and KPI calculations |
| Git & GitHub | Version control and project documentation |

## Dataset

The project uses a synthetic supply chain inventory dataset.

| Attribute | Value |
|---|---:|
| Records | 91,250 |
| Features | 15 |
| SKUs | 50 |
| Warehouses | 5 |
| Suppliers | 10 |
| Regions | 4 |
| Date Range | January – December 2024 |

The dataset contains daily inventory, sales, supplier lead times, reorder points, order quantities, pricing, promotions, and demand forecasts.

**Note:** This is a synthetic dataset used for analytical and portfolio purposes. Results should not be interpreted as actual business performance.

## Data Architecture

The solution uses a dimensional data model organized around a central inventory fact table.

**Fact Table**
- `fact_inventory_daily`

**Dimension Tables**
- `dim_date`
- `dim_sku`
- `dim_warehouse`
- `dim_supplier`

This structure supports consistent reporting and analysis across products, warehouses, suppliers, and time.

## Key Business KPIs

The platform focuses on inventory visibility, stock risk, warehouse efficiency, and procurement analysis.

- **Current Inventory Value:** Monetary value of inventory based on the latest available snapshot.
- **Inventory Units:** Total units currently held in inventory.
- **Reorder Risk Rate:** Percentage of SKU–Warehouse positions classified as Critical or High risk.
- **At-Risk SKUs:** Number of unique SKUs with replenishment risk.
- **Inventory Trends:** Daily and monthly inventory movement.
- **Warehouse Performance:** Comparative inventory and operational analysis across warehouses.
- **Supplier Performance:** Supplier-related analysis using available lead-time and procurement attributes.

## Power BI Dashboard

The interactive Power BI report contains four analytical pages:

### 1. Executive Overview
High-level inventory KPIs and an overall view of inventory performance.

### 2. Inventory Health & Risk
Inventory risk classification, replenishment exposure, and inventory health analysis.

### 3. Warehouse Performance
Comparison of inventory metrics and performance across warehouses.

### 4. Procurement & Suppliers
Supplier analysis and procurement-related insights.

The report includes interactive slicers and synchronized filtering across pages, along with a Reset Filters experience.

## Inventory Risk Classification

Inventory positions are evaluated at the **SKU–Warehouse level**.

Risk categories:

- Critical
- High
- Medium
- Healthy

The Reorder Risk Rate measures the proportion of positions classified as Critical or High.

At-risk SKU count is calculated at the unique SKU level, so it is different from the number of at-risk SKU–Warehouse positions.

## Repository Structure

```text
smart-inventory-project/
│
├── Power BI/
│   ├── smart-inventory.pbip
│   ├── smart-inventory.Report/
│   ├── smart-inventory.SemanticModel/
│   └── DOCUMENTATION.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── analytics_design.md
│   ├── data_dictionary.md
│   ├── kpi_definitions.md
│   └── star_schema.md
│
├── src/
│   ├── etl/
│   │   └── load_to_mysql.py
│   ├── profile_data.py
│   └── test_db_connection.py
│
├── .gitignore
└── README.md
```

Raw and processed datasets are excluded from version control.

## Getting Started

### Prerequisites

- Python
- MySQL Server
- Power BI Desktop
- Git

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/mohamed-mobarak/smart-inventory-analytics.git
   ```

2. Navigate to the project directory:

   ```bash
   cd smart-inventory-analytics
   ```

3. Create and activate a Python virtual environment.

4. Install the required Python dependencies.

5. Configure your MySQL connection using your local environment configuration.

6. Prepare the MySQL database and load the dataset using the ETL scripts.

7. Open `Power BI/smart-inventory.pbip` in Power BI Desktop and configure the data source connection.

**Note:** The raw dataset and database credentials are not included in this repository. You must provide your own dataset and local database configuration.

## Documentation

Additional technical documentation is available in the `docs/` directory:

- Data Dictionary
- Star Schema Design
- KPI Definitions
- Analytics Design

## Project Goals

This project demonstrates practical skills in:

- Data profiling and quality assessment
- Python-based ETL development
- Relational database design
- SQL analytics and business logic
- Dimensional data modeling
- Power BI reporting and DAX
- Business KPI development
- End-to-end analytics project delivery

## Dashboard Preview

### Executive Overview
![Executive Overview](Power%20BI/screenshots/Executive%20Overview.png)

### Inventory Health & Risk
![Inventory Health & Risk](Power%20BI/screenshots/Inventory%20Health%20%26%20Risk.png)

### Warehouse Performance
![Warehouse Performance](Power%20BI/screenshots/Warehouse%20Performance.png)

### Procurement & Suppliers
![Procurement & Suppliers](Power%20BI/screenshots/Procurement%20%26%20Suppliers%20Performance.png)

---

**Built by Mohamed Mobarak**

*Data Analytics | Python | SQL | MySQL | Power BI*