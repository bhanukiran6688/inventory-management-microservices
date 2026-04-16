from pathlib import Path


class Settings:
    """Central configuration for all services."""

    BASE_DIR = Path(__file__).resolve().parent.parent
    DATABASE_PATH = BASE_DIR / "database" / "inventory.db"

    PRODUCT_SERVICE_URL = "http://localhost:8001"
    INVENTORY_SERVICE_URL = "http://localhost:8002"
    ALERT_SERVICE_URL = "http://localhost:8003"

    PRODUCT_SERVICE_PORT = 8001
    INVENTORY_SERVICE_PORT = 8002
    ALERT_SERVICE_PORT = 8003
    GATEWAY_PORT = 8000


settings = Settings()
