import os

import psycopg
from fastapi.testclient import TestClient

from app.main import app


def test_internal_api_reader_can_read_tables_but_cannot_insert():
    with psycopg.connect(
        dbname=os.environ["INTERNAL_DB"],
        user=os.environ["INTERNAL_API_DB_USERNAME"],
        password=os.environ["INTERNAL_API_DB_PASSWORD"],
        host=os.environ["INTERNAL_DB_HOST"],
        port=int(os.environ["INTERNAL_DB_PORT"]),
    ) as connection:
        customer_count = connection.execute(
            "SELECT count(*) FROM customers"
        ).fetchone()[0]
        can_insert_customers = connection.execute(
            "SELECT has_table_privilege(current_user, 'customers', 'INSERT')"
        ).fetchone()[0]

    assert customer_count >= 0
    assert not can_insert_customers


def test_internal_api_collection_endpoints_query_internal_database():
    client = TestClient(app)

    for path in ("/customers", "/orders", "/products"):
        response = client.get(path, params={"limit": 1})

        assert response.status_code == 200
        assert isinstance(response.json(), list)
