import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from common.config import settings

app = FastAPI(title="API Gateway")


async def _forward_request(method: str, url: str, request: Request):
    body = None

    if method in {"POST", "PUT", "PATCH"}:
        body = await request.json()

    async with httpx.AsyncClient() as client:
        response = await client.request(
            method=method,
            url=url,
            json=body,
        )

    return JSONResponse(
        status_code=response.status_code,
        content=response.json(),
    )


@app.post("/products")
async def create_product(request: Request):
    url = f"{settings.PRODUCT_SERVICE_URL}/products"
    return await _forward_request("POST", url, request)


@app.get("/products")
async def list_products(request: Request):
    url = f"{settings.PRODUCT_SERVICE_URL}/products"
    return await _forward_request("GET", url, request)


@app.get("/products/{product_id}")
async def get_product(product_id: int, request: Request):
    url = f"{settings.PRODUCT_SERVICE_URL}/products/{product_id}"
    return await _forward_request("GET", url, request)


@app.post("/inventory/add")
async def add_inventory(request: Request):
    url = f"{settings.INVENTORY_SERVICE_URL}/inventory/add"
    return await _forward_request("POST", url, request)


@app.post("/inventory/remove")
async def remove_inventory(request: Request):
    url = f"{settings.INVENTORY_SERVICE_URL}/inventory/remove"
    return await _forward_request("POST", url, request)


@app.get("/inventory/{product_id}")
async def get_inventory(product_id: int, request: Request):
    url = f"{settings.INVENTORY_SERVICE_URL}/inventory/{product_id}"
    return await _forward_request("GET", url, request)


@app.get("/alerts")
async def get_alerts(request: Request):
    url = f"{settings.ALERT_SERVICE_URL}/alerts"
    return await _forward_request("GET", url, request)
