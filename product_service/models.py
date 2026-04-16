from datetime import datetime, UTC
from typing import List, Optional

from product_service.database import DatabaseManager
from product_service.schemas import ProductCreate, ProductResponse


class ProductRepository:
    """Handles persistence logic for products."""

    @staticmethod
    def create_product(product: ProductCreate) -> ProductResponse:
        created_at = datetime.now(UTC).isoformat()

        with DatabaseManager.get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO products (name, price, created_at)
                VALUES (?, ?, ?)
                """,
                (product.name, product.price, created_at),
            )
            conn.commit()

            product_id = cursor.lastrowid

        return ProductResponse(
            id=product_id,
            name=product.name,
            price=product.price,
            created_at=datetime.fromisoformat(created_at),
        )

    @staticmethod
    def get_product(product_id: int) -> Optional[ProductResponse]:
        with DatabaseManager.get_connection() as conn:
            row = conn.execute(
                """
                SELECT id, name, price, created_at
                FROM products
                WHERE id = ?
                """,
                (product_id,),
            ).fetchone()

        if row is None:
            return None

        return ProductResponse(
            id=row["id"],
            name=row["name"],
            price=row["price"],
            created_at=datetime.fromisoformat(row["created_at"]),
        )

    @staticmethod
    def list_products() -> List[ProductResponse]:
        with DatabaseManager.get_connection() as conn:
            rows = conn.execute(
                """
                SELECT id, name, price, created_at
                FROM products
                ORDER BY id
                """
            ).fetchall()

        products = [
            ProductResponse(
                id=row["id"],
                name=row["name"],
                price=row["price"],
                created_at=datetime.fromisoformat(row["created_at"]),
            )
            for row in rows
        ]

        return products
