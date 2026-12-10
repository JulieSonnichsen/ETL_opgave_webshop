from fastapi import APIRouter, Query

from ..database import connect_internal_db
from ..schemas import Customer


router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("", response_model=list[Customer])
def get_customers(
    name: str | None = None,
    gender: str | None = None,
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[Customer]:
    conditions = []
    parameters = []
    if name is not None:
        conditions.append("customer_name ILIKE %s")
        parameters.append(f"%{name}%")
    if gender is not None:
        conditions.append("LOWER(gender) = LOWER(%s)")
        parameters.append(gender)

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
    parameters.extend((limit, offset))

    with connect_internal_db() as connection:
        rows = connection.execute(
            f"""
            SELECT customer_id, customer_name, gender, birthday
            FROM customers
            {where_clause}
            ORDER BY customer_id
            LIMIT %s OFFSET %s
            """,
            tuple(parameters),
        ).fetchall()

    return [
        Customer(
            customer_id=customer_id,
            customer_name=customer_name,
            gender=gender,
            birthday=birthday,
        )
        for customer_id, customer_name, gender, birthday in rows
    ]
