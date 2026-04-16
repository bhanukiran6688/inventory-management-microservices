from datetime import datetime, UTC
from typing import List

from alert_service.database import DatabaseManager
from alert_service.schemas import AlertResponse

LOW_STOCK_THRESHOLD = 5


class AlertRepository:
    """Handles alert persistence and low-stock detection."""

    @staticmethod
    def _store_alert(product_id: int, message: str) -> None:
        timestamp = datetime.now(UTC).isoformat()

        with DatabaseManager.get_connection() as conn:
            conn.execute(
                """
                INSERT INTO alerts (product_id, alert_message, timestamp)
                VALUES (?, ?, ?)
                """,
                (product_id, message, timestamp),
            )
            conn.commit()

    @staticmethod
    def _fetch_inventory():
        with DatabaseManager.get_connection() as conn:
            rows = conn.execute(
                """
                SELECT product_id, quantity
                FROM inventory
                """
            ).fetchall()
        
        return rows

    @staticmethod
    def evaluate_low_stock() -> None:
        """
        Checks inventory levels and generates alerts for items
        below the defined threshold.
        """
        inventory_records = AlertRepository._fetch_inventory()

        for record in inventory_records:
            quantity = record["quantity"]
            product_id = record["product_id"]

            if quantity < LOW_STOCK_THRESHOLD:
                message = (
                    f"Product {product_id} stock below threshold "
                    f"({quantity} remaining)"
                )

                AlertRepository._store_alert(product_id, message)

    @staticmethod
    def list_alerts() -> List[AlertResponse]:
        with DatabaseManager.get_connection() as conn:
            rows = conn.execute(
                """
                SELECT id, product_id, alert_message, timestamp
                FROM alerts
                ORDER BY timestamp DESC
                """
            ).fetchall()

        alerts = [
            AlertResponse(
                id=row["id"],
                product_id=row["product_id"],
                alert_message=row["alert_message"],
                timestamp=datetime.fromisoformat(row["timestamp"]),
            )
            for row in rows
        ]

        return alerts
