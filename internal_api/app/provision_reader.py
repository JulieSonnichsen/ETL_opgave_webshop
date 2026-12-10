import os

from shared.db_roles import provision_readonly_role


def provision_reader() -> None:
    provision_readonly_role(
        database=os.environ["INTERNAL_DB"],
        admin_user=os.environ["INTERNAL_DB_USERNAME"],
        admin_password=os.environ["INTERNAL_DB_PASSWORD"],
        reader_user=os.environ["INTERNAL_API_DB_USERNAME"],
        reader_password=os.environ["INTERNAL_API_DB_PASSWORD"],
        host=os.environ["INTERNAL_DB_HOST"],
        port=int(os.environ["INTERNAL_DB_PORT"]),
    )


if __name__ == "__main__":
    provision_reader()
