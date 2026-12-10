import psycopg
from psycopg import sql


def provision_readonly_role(
    *,
    database: str,
    admin_user: str,
    admin_password: str,
    reader_user: str,
    reader_password: str,
    host: str,
    port: int,
) -> None:
    if reader_user == admin_user:
        raise ValueError(
            "The reader role must differ from the database admin role"
        )

    with psycopg.connect(
        dbname=database,
        user=admin_user,
        password=admin_password,
        host=host,
        port=port,
        autocommit=True,
    ) as connection:
        role_exists = connection.execute(
            "SELECT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = %s)",
            (reader_user,),
        ).fetchone()[0]
        role_command = "ALTER ROLE" if role_exists else "CREATE ROLE"
        connection.execute(
            sql.SQL(
                "{} {} WITH LOGIN NOINHERIT NOSUPERUSER NOCREATEDB "
                "NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD {}"
            ).format(
                sql.SQL(role_command),
                sql.Identifier(reader_user),
                sql.Literal(reader_password),
            )
        )
        connection.execute(
            sql.SQL("GRANT CONNECT ON DATABASE {} TO {}").format(
                sql.Identifier(database),
                sql.Identifier(reader_user),
            )
        )
        connection.execute(
            sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(
                sql.Identifier(reader_user),
            )
        )
        connection.execute(
            sql.SQL("GRANT SELECT ON ALL TABLES IN SCHEMA public TO {}").format(
                sql.Identifier(reader_user),
            )
        )
        connection.execute(
            sql.SQL(
                "ALTER DEFAULT PRIVILEGES FOR ROLE {} IN SCHEMA public "
                "GRANT SELECT ON TABLES TO {}"
            ).format(
                sql.Identifier(admin_user),
                sql.Identifier(reader_user),
            )
        )
