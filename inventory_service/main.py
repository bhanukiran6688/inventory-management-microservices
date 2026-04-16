import httpx
from datetime import datetime, UTC
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException

from common.config import settings
from inventory_service.database import DatabaseManager
from inventory_service.schemas import InventoryAdd, InventoryRemove, InventoryResponse


@asynccontextmanager
async def lifespan(_: FastAPI):
    DatabaseManager.initialize_database()
    yield


app = FastAPI(title="Inventory Service", lifespan=lifespan)


def _validate_product(product_id: int) -> None:
    try:
        response = httpx.get(
            f"{settings.PRODUCT_SERVICE_URL}/products/{product_id}",
            timeout=10,
        )
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Product service unavailable")

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Product does not exist")



@app.post("/inventory/add", response_model=InventoryResponse)
def add_inventory(data: InventoryAdd) -> InventoryResponse:
    _validate_product(data.product_id)

    with DatabaseManager.get_connection() as conn:
        row = conn.execute(
            """
            SELECT quantity
            FROM inventory
            WHERE product_id = ?
            """,
            (data.product_id,),
        ).fetchone()

        new_quantity = data.quantity if row is None else row["quantity"] + data.quantity
        updated_at = datetime.now(UTC).isoformat()

        conn.execute(
            """
            INSERT INTO inventory (product_id, quantity, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(product_id)
            DO UPDATE SET
                quantity = excluded.quantity,
                updated_at = excluded.updated_at
            """,
            (data.product_id, new_quantity, updated_at),
        )

        conn.commit()

    return InventoryResponse(
        product_id=data.product_id,
        quantity=new_quantity,
        updated_at=datetime.fromisoformat(updated_at),
    )


@app.post("/inventory/remove", response_model=InventoryResponse)
def remove_inventory(data: InventoryRemove) -> InventoryResponse:
    with DatabaseManager.get_connection() as conn:
        row = conn.execute(
            """
            SELECT quantity
            FROM inventory
            WHERE product_id = ?
            """,
            (data.product_id,),
        ).fetchone()

        if row is None:
            raise HTTPException(status_code=404, detail="Inventory not found")

        if row["quantity"] < data.quantity:
            raise HTTPException(status_code=400, detail="Insufficient stock")

        new_quantity = row["quantity"] - data.quantity
        updated_at = datetime.now(UTC).isoformat()

        conn.execute(
            """
            UPDATE inventory
            SET quantity = ?, updated_at = ?
            WHERE product_id = ?
            """,
            (new_quantity, updated_at, data.product_id),
        )

        conn.commit()

    return InventoryResponse(
        product_id=data.product_id,
        quantity=new_quantity,
        updated_at=datetime.fromisoformat(updated_at),
    )


@app.get("/inventory/{product_id}", response_model=InventoryResponse)
def get_inventory(product_id: int) -> InventoryResponse:
    with DatabaseManager.get_connection() as conn:
        row = conn.execute(
            """
            SELECT product_id, quantity, updated_at
            FROM inventory
            WHERE product_id = ?
            """,
            (product_id,),
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Inventory not found")

    return InventoryResponse(
        product_id=row["product_id"],
        quantity=row["quantity"],
        updated_at=datetime.fromisoformat(row["updated_at"]),
    )
