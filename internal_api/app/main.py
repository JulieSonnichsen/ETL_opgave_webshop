from collections.abc import Mapping
from typing import Any

from fastapi import FastAPI

from shared.fault_engine import FaultEngine

from app.routes.customers import router as customers_router
from app.routes.orders import router as orders_router
from app.routes.products import router as products_router


def create_app(
    fault_mode: str = "normal",
    fault_options: Mapping[str, Mapping[str, Any]] | None = None,
) -> FastAPI:
    application = FastAPI(title="Internal Data API")
    application.include_router(customers_router)
    application.include_router(orders_router)
    application.include_router(products_router)

    @application.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    application.add_middleware(
        FaultEngine,
        mode=fault_mode,
        fault_options=fault_options,
    )
    return application


app = create_app()
