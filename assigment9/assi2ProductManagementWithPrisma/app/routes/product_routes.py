from typing import Optional
from fastapi import APIRouter, Query
from app.schema.product_schema import ProductRead, ProductCreate
from app.crud.product_crud import create_product, search_products
from app.config.database import prisma

router = APIRouter(prefix="/product", tags=["Products"])

@router.post("/", response_model=ProductCreate)
async def add_product(payload:ProductCreate):
    return await create_product(prisma, payload)

@router.get("/", response_model=list[ProductRead])
async def search_products(q: Optional[str] = Query(None),
    company_id: Optional[int] = Query(None),
    skip: int = 0,
    limit: int = 50
    ):
    return await search_products(prisma, q, company_id, skip, limit)