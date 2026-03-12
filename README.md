# 📦 Retail Sales Data Pipeline (AWS → Airbyte → MotherDuck)

A modern cloud-based **Data Engineering pipeline** that ingests raw retail datasets from cloud storage, integrates them using a data ingestion platform, and loads them into a scalable analytics warehouse where SQL transformations power business insights.

This project demonstrates the **end-to-end implementation of a modern ELT pipeline**, including data ingestion, integration, warehousing, validation, and analytical modeling.

---

# 🚀 Project Overview

The goal of this project is to build a **scalable retail sales data pipeline** capable of:

- Ingesting raw datasets into cloud storage
- Automating data integration
- Loading structured data into a warehouse
- Validating pipeline accuracy
- Creating analytical views for reporting

The pipeline was built using modern cloud data engineering tools including **Amazon S3**, **Airbyte**, and **MotherDuck**.

---

# 🏗 Architecture Diagram

#### Retail Datasets
```sql
(Sales, Customers, Products)
|
v
+--------------------+
| Amazon S3 |
| Raw Data Storage |
| (Data Lake Layer) |
+--------------------+
|
v
+--------------------+
| Airbyte |
| Data Integration |
| ELT Pipeline |
+--------------------+
|
v
+--------------------+
| MotherDuck |
| Data Warehouse |
| SQL Processing |
+--------------------+
|
v
+--------------------+
| Analytical Views |
| sales_summary |
| top_products |
+--------------------+
|
v
+--------------------+
| BI / Analytics |
| Dashboards |
+--------------------+
```

# ⚙️ Pipeline Workflow

## 1️⃣ Data Ingestion Layer

Raw datasets were uploaded to **Amazon S3** using Python scripts.

Directory structure:
```sql
raw/
sales/
customers/
products/
```


This acts as the **data lake layer** of the pipeline.

---

## 2️⃣ Data Integration Layer

**Airbyte** was used to automate data ingestion from S3 into the warehouse.

Configuration:

- Source: Amazon S3 (CSV files)
- Destination: MotherDuck
- Sync Mode: **Full Refresh | Overwrite**

Airbyte handled:

- Data extraction
- Schema detection
- Table creation
- Data loading

---

## 3️⃣ Data Warehouse Layer

Data was loaded into **MotherDuck**, a modern cloud analytics warehouse powered by DuckDB.

The pipeline created three main tables:

sales |
customers |
products


These tables serve as the **core analytical datasets**.

---

## 4️⃣ Data Validation Layer

SQL queries were used to confirm pipeline accuracy.

Validation checks included:

- Row count verification
- Missing value checks
- Source vs destination comparisons

Example:

```sql
SELECT COUNT(*) FROM sales;

```

This ensured data completeness and reliability.


5️⃣ Analytics Layer

Two analytical views were created to enable business insights.

sales_summary

Aggregates product sales and revenue metrics.




```sql
CREATE VIEW sales_summary AS
SELECT
    product_id,
    SUM(quantity) AS total_units_sold,
    SUM(price * quantity) AS total_revenue
FROM sales
GROUP BY product_id;

```

top_products

Ranks products by revenue performance.

```sql
CREATE VIEW top_products AS
SELECT
product_id,
SUM(price * quantity) AS revenue
FROM sales
GROUP BY product_id
ORDER BY revenue DESC
```

These views provide a semantic layer for analytics and reporting.

📊 Key Features

- Cloud-based data pipeline

- Automated data ingestion

- Data warehouse integration

- SQL-based validation

- Analytical view modeling

- Scalable ELT architecture

### 🧰 Tools & Technologies Used

Cloud Storage

### Amazon S3

- Used as the data lake layer for storing raw datasets.

### Data Integration

#### Airbyte

- Open-source data integration platform used to automate data ingestion pipelines.

Features used:

- Source connectors

- Destination connectors

- Sync monitoring

- Schema detection

### Data Warehouse

#### MotherDuck

- Cloud analytics warehouse built on DuckDB for high-performance SQL analytics.

### Programming & Querying
### Python

Used for uploading datasets to S3.

Libraries used:

- boto3

- pandas

- python-dotenv

### SQL

Used for:

- Data validation

- Data transformation

- Analytical views
## 📂 Project Structure

```sql
retail-data-pipeline
│
├── data
│ ├── sales.csv
│ ├── customers.csv
│ └── products.csv
│
├── scripts
│ └── upload_to_s3.py
│
├── sql
│ ├── validation_queries.sql
│ └── analytics_views.sql
│
├── architecture
│ └── pipeline_diagram.md
│
└── README.md

```

### 📈 Skills Demonstrated

This project demonstrates practical experience in:

- Cloud Data Engineering

- ELT Pipeline Design

- Data Integration Tools

- Data Warehouse Architecture

- SQL Analytics Modeling

- Data Validation Strategies

### 🎯 Learning Outcomes

Through this project, I gained hands-on experience with:

- Designing modern cloud data pipelines

- Automating ingestion workflows

- Validating warehouse data accuracy

- Building analytical SQL views for reporting

## 👨‍💻 Author

Adenuga Olajide

Data Engineer | Software Engineer

Portfolio:
https://nugagee.com.ng

GitHub:
https://github.com/nugagee
