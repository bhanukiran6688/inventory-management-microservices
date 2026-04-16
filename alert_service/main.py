from typing import List
from fastapi import FastAPI
from contextlib import asynccontextmanager

from alert_service.database import DatabaseManager
from alert_service.models import AlertRepository
from alert_service.schemas import AlertResponse


@asynccontextmanager
async def lifespan(_: FastAPI):
    DatabaseManager.initialize_database()
    yield


app = FastAPI(title="Alert Service", lifespan=lifespan)


@app.get("/alerts", response_model=List[AlertResponse])
def get_alerts() -> List[AlertResponse]:
    """
    Each request evaluates the current inventory state and records
    alerts if stock is below threshold.
    """
    AlertRepository.evaluate_low_stock()
    return AlertRepository.list_alerts()
