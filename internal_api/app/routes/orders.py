from datetime import date, timedelta

from fastapi import APIRouter, HTTPException, Query

from ..database import connect_internal_db
from ..schemas import OrderDetail, OrderLine


router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("", response_model=list[OrderDetail])
def get_orders(
    customer_id: int | None = Query(default=None, gt=0),
    from_date: date | None = None,
    to_date: date | None = None,
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[OrderDetail]:
    if from_date is not None and to_date is not None and from_date > to_date:
        raise HTTPException(
            status_code=422,
            detail="from_date must be on or before to_date",
        )

    conditions = []
    parameters = []
    if customer_id is not None:
        conditions.append("o.customer_id = %s")
        parameters.append(customer_id)
    if from_date is not None:
        conditions.append("o.order_date >= %s")
        parameters.append(from_date)
    if to_date is not None:
        conditions.append("o.order_date < %s")
        parameters.append(to_date + timedelta(days=1))

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
    parameters.extend((limit, offset))

    with connect_internal_db() as connection:
        rows = connection.execute(
            f"""
            SELECT
                o.order_id,
                o.customer_id,
                c.customer_name,
                o.address,
                o.order_date,
                ol.order_line_id,
                ol.product_id,
                p.manufactorer,
                p.model_name,
                ol.quantity,
                ol.price
            FROM (
                SELECT o.order_id, o.customer_id, o.address, o.order_date
                FROM orders AS o
                {where_clause}
                ORDER BY o.order_date DESC NULLS LAST, o.order_id DESC
                LIMIT %s OFFSET %s
            ) AS o
            JOIN customers AS c ON c.customer_id = o.customer_id
            LEFT JOIN order_lines AS ol ON ol.order_id = o.order_id
            LEFT JOIN products AS p ON p.product_id = ol.product_id
            ORDER BY
                o.order_date DESC NULLS LAST,
                o.order_id DESC,
                ol.order_line_id
            """,
            tuple(parameters),
        ).fetchall()

    orders: dict[int, OrderDetail] = {}
    for (
        order_id,
        customer_id,
        customer_name,
        address,
        order_date,
        order_line_id,
        product_id,
        manufacturer,
        model_name,
        quantity,
        price,
    ) in rows:
        order = orders.setdefault(
            order_id,
            OrderDetail(
                order_id=order_id,
                customer_id=customer_id,
                customer_name=customer_name,
                address=address,
                order_date=order_date,
                lines=[],
            ),
        )
        if order_line_id is not None:
            order.lines.append(
                OrderLine(
                    order_line_id=order_line_id,
                    product_id=product_id,
                    manufacturer=manufacturer,
                    model_name=model_name,
                    quantity=quantity,
                    price=price,
                )
            )

    return list(orders.values())


@router.get("/{order_id}", response_model=OrderDetail)
def get_order(order_id: int) -> OrderDetail:
    with connect_internal_db() as connection:
        row = connection.execute(
            """
            SELECT
                o.order_id,
                o.customer_id,
                c.customer_name,
                o.address,
                o.order_date
            FROM orders AS o
            JOIN customers AS c ON c.customer_id = o.customer_id
            WHERE o.order_id = %s
            """,
            (order_id,),
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Order not found")

        line_rows = connection.execute(
            """
            SELECT
                ol.order_line_id,
                ol.product_id,
                p.manufactorer,
                p.model_name,
                ol.quantity,
                ol.price
            FROM order_lines AS ol
            JOIN products AS p ON p.product_id = ol.product_id
            WHERE ol.order_id = %s
            ORDER BY ol.order_line_id
            """,
            (order_id,),
        ).fetchall()

    order_id, customer_id, customer_name, address, order_date = row
    return OrderDetail(
        order_id=order_id,
        customer_id=customer_id,
        customer_name=customer_name,
        address=address,
        order_date=order_date,
        lines=[
            OrderLine(
                order_line_id=order_line_id,
                product_id=product_id,
                manufacturer=manufacturer,
                model_name=model_name,
                quantity=quantity,
                price=price,
            )
            for (
                order_line_id,
                product_id,
                manufacturer,
                model_name,
                quantity,
                price,
            ) in line_rows
        ],
    )
