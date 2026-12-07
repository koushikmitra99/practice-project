import pandas as pd
import sqlite3


def run_etl(db_path="warehouse.db", csv_path="orders.csv"):
    conn = sqlite3.connect(db_path)

    # EXTRACT + LOAD: CSV -> raw_orders, unchanged
    df = pd.read_csv(csv_path)
    df.to_sql("raw_orders", conn, if_exists="replace", index=False)

    # TRANSFORM: raw_orders -> clean_orders
    conn.execute("DROP TABLE IF EXISTS clean_orders")
    conn.execute("""
        CREATE TABLE clean_orders AS
        WITH ranked AS (
            SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_id) AS rn
            FROM raw_orders
        )
        SELECT order_id, customer, amount, order_date
        FROM ranked
        WHERE rn = 1 AND customer IS NOT NULL AND amount > 0
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    run_etl()
    print("ETL finished: warehouse.db created")