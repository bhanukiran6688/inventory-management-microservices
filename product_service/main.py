from typing import List
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException

from product_service.database import DatabaseManager
from product_service.models import ProductRepository
from product_service.schemas import ProductCreate, ProductResponse


@asynccontextmanager
async def lifespan(_: FastAPI):
    DatabaseManager.initialize_database()
    yield


app = FastAPI(title="Product Service", lifespan=lifespan)


@app.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate) -> ProductResponse:
    return ProductRepository.create_product(product)


@app.get("/products", response_model=List[ProductResponse])
def list_products() -> List[ProductResponse]:
    return ProductRepository.list_products()


@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int) -> ProductResponse:
    product = ProductRepository.get_product(product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product
