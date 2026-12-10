import os

import psycopg


def connect_internal_db() -> psycopg.Connection:
    return psycopg.connect(
        dbname=os.environ["INTERNAL_DB"],
        user=os.environ["INTERNAL_API_DB_USERNAME"],
        password=os.environ["INTERNAL_API_DB_PASSWORD"],
        host=os.environ["INTERNAL_DB_HOST"],
        port=int(os.environ["INTERNAL_DB_PORT"]),
    )
