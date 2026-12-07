import sqlite3
from etl import run_etl

run_etl()
conn = sqlite3.connect("warehouse.db")


def query(sql):
    return conn.execute(sql).fetchone()[0]


def test_raw_row_count():
    assert query("SELECT COUNT(*) FROM raw_orders") == 12


def test_no_duplicate_orders():
    assert query("SELECT COUNT(*) - COUNT(DISTINCT order_id) FROM clean_orders") == 0


def test_no_missing_customers():
    assert query("SELECT COUNT(*) FROM clean_orders WHERE customer IS NULL") == 0


def test_no_negative_amounts():
    assert query("SELECT COUNT(*) FROM clean_orders WHERE amount <= 0") == 0


def test_clean_row_count():
    assert query("SELECT COUNT(*) FROM clean_orders") == 9


def test_total_revenue():
    assert query("SELECT ROUND(SUM(amount), 2) FROM clean_orders") == 1131.49