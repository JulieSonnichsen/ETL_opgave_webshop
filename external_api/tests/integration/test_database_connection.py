import os

import psycopg
from fastapi.testclient import TestClient

from app.main import app


def test_external_api_reader_can_read_tables_but_cannot_insert():
    with psycopg.connect(
        dbname=os.environ["PRODUCT_DB"],
        user=os.environ["PRODUCT_DB_READER_USERNAME"],
        password=os.environ["PRODUCT_DB_READER_PASSWORD"],
        host=os.environ["PRODUCT_DB_HOST"],
        port=int(os.environ["PRODUCT_DB_PORT"]),
    ) as connection:
        product_count = connection.execute(
            "SELECT count(*) FROM products"
        ).fetchone()[0]
        can_insert_products = connection.execute(
            "SELECT has_table_privilege(current_user, 'products', 'INSERT')"
        ).fetchone()[0]

    response = TestClient(app).get("/products")

    assert product_count >= 0
    assert not can_insert_products
    assert response.status_code == 200
    assert isinstance(response.json(), list)
