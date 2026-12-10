from datetime import date, datetime

from pydantic import BaseModel


class Customer(BaseModel):
    customer_id: int
    customer_name: str | None
    gender: str | None
    birthday: date | None


class Product(BaseModel):
    product_id: int
    manufacturer: str | None
    model_name: str | None
    category: str | None
    current_price: float | None


class Order(BaseModel):
    order_id: int
    customer_id: int
    customer_name: str | None
    address: str | None
    order_date: datetime | None


class OrderLine(BaseModel):
    order_line_id: int
    product_id: int
    manufacturer: str | None
    model_name: str | None
    quantity: int | None
    price: float | None


class OrderDetail(Order):
    lines: list[OrderLine]
