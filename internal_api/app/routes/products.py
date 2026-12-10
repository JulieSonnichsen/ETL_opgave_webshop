from fastapi import APIRouter, Query

from ..database import connect_internal_db
from ..schemas import Product


router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=list[Product])
def get_products(
    category: str | None = None,
    manufacturer: str | None = None,
    model_name: str | None = None,
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[Product]:
    conditions = []
    parameters = []
    for column, filter_value in (
        ("category", category),
        ("manufactorer", manufacturer),
        ("model_name", model_name),
    ):
        if filter_value is not None:
            conditions.append(f"LOWER({column}) = LOWER(%s)")
            parameters.append(filter_value)

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
    parameters.extend((limit, offset))

    with connect_internal_db() as connection:
        rows = connection.execute(
            f"""
            SELECT
                product_id,
                manufactorer,
                model_name,
                category,
                current_price
            FROM products
            {where_clause}
            ORDER BY product_id
            LIMIT %s OFFSET %s
            """,
            tuple(parameters),
        ).fetchall()

    return [
        Product(
            product_id=product_id,
            manufacturer=manufacturer,
            model_name=model_name,
            category=category,
            current_price=current_price,
        )
        for (
            product_id,
            manufacturer,
            model_name,
            category,
            current_price,
        ) in rows
    ]
