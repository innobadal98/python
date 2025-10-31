from fastapi import APIRouter
from app.config.database import prisma
from app.crud.category_crud import create_category, get_categories
from app.schema.category_schema import CategoryCreate, CategoryRead
from typing import List

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=CategoryRead)
async def add_category(payload: CategoryCreate):
    return await create_category(prisma, payload)

@router.get("/", response_model=List[CategoryRead])
async def list_categories():
    return await get_categories(prisma)
