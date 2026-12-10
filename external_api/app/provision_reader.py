import os

from shared.db_roles import provision_readonly_role


def provision_reader() -> None:
    provision_readonly_role(
        database=os.environ["PRODUCT_DB"],
        admin_user=os.environ["PRODUCT_DB_USERNAME"],
        admin_password=os.environ["PRODUCT_DB_PASSWORD"],
        reader_user=os.environ["PRODUCT_DB_READER_USERNAME"],
        reader_password=os.environ["PRODUCT_DB_READER_PASSWORD"],
        host=os.environ["PRODUCT_DB_HOST"],
        port=int(os.environ["PRODUCT_DB_PORT"]),
    )


if __name__ == "__main__":
    provision_reader()
