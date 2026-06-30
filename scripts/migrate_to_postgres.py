"""
Phase 4 migration: export the 3 Phase 2 clean views from DuckDB and load
them into Postgres as plain tables for Power BI to connect to.
Also loads the Phase 3b customer_segments CSV (produced by the segmentation notebook).
"""
import os
import duckdb
import psycopg2

DUCKDB_PATH = "data/ecommerce.duckdb"
EXPORT_DIR = "data/exports"

PG_HOST = "localhost"
PG_PORT = 5432
PG_USER = "postgres"
PG_PASSWORD = "Oxford123Vision"
PG_DB = "ecommerce"

# --- Step 1: export the 3 views to CSV -------------------------------------

os.makedirs(EXPORT_DIR, exist_ok=True)

con = duckdb.connect(DUCKDB_PATH, read_only=True)
con.execute(f"COPY view_orders_enriched TO '{EXPORT_DIR}/orders_enriched.csv' (HEADER, DELIMITER ',')")
con.execute(f"COPY view_orders_reviews TO '{EXPORT_DIR}/orders_reviews.csv' (HEADER, DELIMITER ',')")
con.execute(f"COPY view_seller_reviews TO '{EXPORT_DIR}/seller_reviews.csv' (HEADER, DELIMITER ',')")
con.close()
print("Exported 3 CSVs to", EXPORT_DIR)

# --- Step 2: create the database if it doesn't exist ------------------------

conn = psycopg2.connect(host=PG_HOST, port=PG_PORT, user=PG_USER, password=PG_PASSWORD, dbname="postgres")
conn.autocommit = True
cur = conn.cursor()
cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (PG_DB,))
if cur.fetchone() is None:
    cur.execute(f"CREATE DATABASE {PG_DB}")
    print(f"Created database {PG_DB}")
else:
    print(f"Database {PG_DB} already exists")
cur.close()
conn.close()

# --- Step 3: create tables and load data ------------------------------------

conn = psycopg2.connect(host=PG_HOST, port=PG_PORT, user=PG_USER, password=PG_PASSWORD, dbname=PG_DB)
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS orders_enriched")
cur.execute("""
    CREATE TABLE orders_enriched (
        customer_state TEXT,
        customer_id TEXT,
        customer_unique_id TEXT,
        order_id TEXT,
        order_status TEXT,
        order_purchase_timestamp TIMESTAMP,
        order_estimated_delivery_date TIMESTAMP,
        order_delivered_customer_date TIMESTAMP,
        price DOUBLE PRECISION,
        currency TEXT,
        order_item_id BIGINT,
        product_id TEXT,
        product_category_name_english TEXT
    )
""")

cur.execute("DROP TABLE IF EXISTS orders_reviews")
cur.execute("""
    CREATE TABLE orders_reviews (
        order_id TEXT,
        order_status TEXT,
        order_purchase_timestamp TIMESTAMP,
        order_estimated_delivery_date TIMESTAMP,
        order_delivered_customer_date TIMESTAMP,
        review_id TEXT,
        review_score BIGINT,
        review_comment_message TEXT
    )
""")

cur.execute("DROP TABLE IF EXISTS seller_reviews")
cur.execute("""
    CREATE TABLE seller_reviews (
        order_id TEXT,
        review_id TEXT,
        review_score BIGINT,
        review_comment_message TEXT,
        seller_id TEXT,
        product_category_name_english TEXT
    )
""")

cur.execute("DROP TABLE IF EXISTS customer_segments")
cur.execute("""
    CREATE TABLE customer_segments (
        customer_unique_id TEXT,
        last_order_date TIMESTAMP,
        order_count BIGINT,
        total_spend DOUBLE PRECISION,
        recency_days INTEGER,
        r_score INTEGER,
        f_score INTEGER,
        m_score INTEGER,
        segment TEXT
    )
""")

conn.commit()
print("Created 4 tables")

with open(f"{EXPORT_DIR}/orders_enriched.csv", "r", encoding="utf-8") as f:
    cur.copy_expert("COPY orders_enriched FROM STDIN WITH (FORMAT csv, HEADER)", f)

with open(f"{EXPORT_DIR}/orders_reviews.csv", "r", encoding="utf-8") as f:
    cur.copy_expert("COPY orders_reviews FROM STDIN WITH (FORMAT csv, HEADER)", f)

with open(f"{EXPORT_DIR}/seller_reviews.csv", "r", encoding="utf-8") as f:
    cur.copy_expert("COPY seller_reviews FROM STDIN WITH (FORMAT csv, HEADER)", f)

with open(f"{EXPORT_DIR}/customer_segments.csv", "r", encoding="utf-8") as f:
    cur.copy_expert("COPY customer_segments FROM STDIN WITH (FORMAT csv, HEADER)", f)

conn.commit()
print("Loaded all 4 tables")

# --- Step 4: verify row counts -----------------------------------------------

for table, expected in [("orders_enriched", 111023), ("orders_reviews", 99224), ("seller_reviews", 110750), ("customer_segments", 92079)]:
    cur.execute(f"SELECT COUNT(*) FROM {table}")
    actual = cur.fetchone()[0]
    status = "OK" if actual == expected else "MISMATCH"
    print(f"{table}: expected {expected}, got {actual} [{status}]")

cur.close()
conn.close()
