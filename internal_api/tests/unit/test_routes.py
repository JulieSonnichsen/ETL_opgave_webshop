from datetime import date
from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from app.main import create_app


def set_database_environment(monkeypatch):
    monkeypatch.setenv("INTERNAL_DB", "internal_db")
    monkeypatch.setenv("INTERNAL_API_DB_USERNAME", "internal_api_reader")
    monkeypatch.setenv("INTERNAL_API_DB_PASSWORD", "reader_password")
    monkeypatch.setenv("INTERNAL_DB_HOST", "localhost")
    monkeypatch.setenv("INTERNAL_DB_PORT", "5432")


def mock_connection(monkeypatch):
    connection = MagicMock()
    connection.__enter__.return_value = connection
    connect = MagicMock(return_value=connection)
    monkeypatch.setattr("app.database.psycopg.connect", connect)
    return connection, connect


def test_get_customers_returns_raw_customer_fields_and_uses_pagination(
    monkeypatch,
):
    set_database_environment(monkeypatch)
    connection, connect = mock_connection(monkeypatch)
    connection.execute.return_value.fetchall.return_value = [
        (7, "Jordan Smith", "non-binary", "1990-04-03"),
    ]

    response = TestClient(create_app()).get(
        "/customers",
        params={"name": "Jordan", "gender": "non-binary", "limit": 10, "offset": 5},
    )

    assert response.status_code == 200
    assert response.json() == [
        {
            "customer_id": 7,
            "customer_name": "Jordan Smith",
            "gender": "non-binary",
            "birthday": "1990-04-03",
        }
    ]
    query, parameters = connection.execute.call_args.args
    assert "customer_name ILIKE %s" in query
    assert "LOWER(gender) = LOWER(%s)" in query
    assert parameters == ("%Jordan%", "non-binary", 10, 5)
    connect.assert_called_once_with(
        dbname="internal_db",
        user="internal_api_reader",
        password="reader_password",
        host="localhost",
        port=5432,
    )


def test_get_orders_filters_by_customer_and_inclusive_date_range(monkeypatch):
    set_database_environment(monkeypatch)
    connection, _ = mock_connection(monkeypatch)
    connection.execute.return_value.fetchall.return_value = [
        (
            11,
            7,
            "Jordan Smith",
            "123 Example Street",
            None,
            21,
            3,
            "Acme",
            "Laptop A",
            2,
            499.99,
        ),
    ]

    response = TestClient(create_app()).get(
        "/orders",
        params={
            "customer_id": 7,
            "from_date": "2024-05-01",
            "to_date": "2024-05-02",
            "limit": 5,
            "offset": 2,
        },
    )

    assert response.status_code == 200
    assert response.json() == [
        {
            "order_id": 11,
            "customer_id": 7,
            "customer_name": "Jordan Smith",
            "address": "123 Example Street",
            "order_date": None,
            "lines": [
                {
                    "order_line_id": 21,
                    "product_id": 3,
                    "manufacturer": "Acme",
                    "model_name": "Laptop A",
                    "quantity": 2,
                    "price": 499.99,
                }
            ],
        }
    ]
    query, parameters = connection.execute.call_args.args
    assert "o.customer_id = %s" in query
    assert "o.order_date >= %s" in query
    assert "o.order_date < %s" in query
    assert "LEFT JOIN order_lines AS ol" in query
    assert "LIMIT %s OFFSET %s" in query
    assert parameters == (
        7,
        date(2024, 5, 1),
        date(2024, 5, 3),
        5,
        2,
    )


def test_get_orders_groups_lines_and_keeps_orders_with_no_lines(monkeypatch):
    set_database_environment(monkeypatch)
    connection, _ = mock_connection(monkeypatch)
    connection.execute.return_value.fetchall.return_value = [
        (12, 8, "Alex Doe", None, None, 31, 5, "Acme", "Phone B", 1, 299.0),
        (12, 8, "Alex Doe", None, None, 32, 6, "Widget", "Tablet C", 2, 199.0),
        (11, 7, "Jordan Smith", None, None, None, None, None, None, None, None),
    ]

    response = TestClient(create_app()).get("/orders")

    assert response.status_code == 200
    orders = response.json()
    assert len(orders) == 2
    assert orders[0]["order_id"] == 12
    assert [line["order_line_id"] for line in orders[0]["lines"]] == [31, 32]
    assert orders[1]["order_id"] == 11
    assert orders[1]["lines"] == []


def test_get_order_includes_customer_and_order_line_data(monkeypatch):
    set_database_environment(monkeypatch)
    connection, _ = mock_connection(monkeypatch)
    order_result = MagicMock()
    order_result.fetchone.return_value = (
        11,
        7,
        "Jordan Smith",
        "123 Example Street",
        None,
    )
    lines_result = MagicMock()
    lines_result.fetchall.return_value = [
        (21, 3, "Acme", "Laptop A", 2, 499.99),
    ]
    connection.execute.side_effect = [order_result, lines_result]

    response = TestClient(create_app()).get("/orders/11")

    assert response.status_code == 200
    assert response.json() == {
        "order_id": 11,
        "customer_id": 7,
        "customer_name": "Jordan Smith",
        "address": "123 Example Street",
        "order_date": None,
        "lines": [
            {
                "order_line_id": 21,
                "product_id": 3,
                "manufacturer": "Acme",
                "model_name": "Laptop A",
                "quantity": 2,
                "price": 499.99,
            }
        ],
    }
    assert connection.execute.call_args_list[0].args[1] == (11,)
    assert connection.execute.call_args_list[1].args[1] == (11,)


def test_get_order_returns_404_when_missing(monkeypatch):
    set_database_environment(monkeypatch)
    connection, _ = mock_connection(monkeypatch)
    connection.execute.return_value.fetchone.return_value = None

    response = TestClient(create_app()).get("/orders/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Order not found"}


def test_internal_api_uses_shared_fault_engine():
    response = TestClient(
        create_app(fault_mode="service_unavailable")
    ).get("/health")

    assert response.status_code == 503
