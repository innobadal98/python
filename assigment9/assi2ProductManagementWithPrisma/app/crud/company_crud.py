from prisma import Prisma
from fastapi import HTTPException
from app.schema.company_schema import CompanyCreate

async def create_company(db: Prisma, company_in: CompanyCreate):
    existing = await db.company.find_first(where={"name": company_in.name})
    if existing:
        raise HTTPException(status_code=400, detail="Company already exists")

    return await db.company.create(data=company_in.dict())

async def get_companies(db: Prisma):
    return await db.company.find_many()
