from prisma import Prisma
from fastapi import HTTPException
from app.schema.category_schema import CategoryCreate

async def create_category(db: Prisma, category_in: CategoryCreate):
    existing = await db.category.find_first(where={"name": category_in.name})
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    return await db.category.create(data=category_in.dict())

async def get_categories(db: Prisma):
    return await db.category.find_many()
