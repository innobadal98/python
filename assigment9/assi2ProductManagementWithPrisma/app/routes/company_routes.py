from fastapi import APIRouter, Depends
from app.config.database import prisma
from app.crud.company_crud import create_company, get_companies
from app.schema.company_schema import CompanyCreate, CompanyRead
from typing import List

router = APIRouter(prefix="/companies", tags=["Companies"])

@router.post("/", response_model=CompanyRead)
async def add_company(payload: CompanyCreate):
    return await create_company(prisma, payload)

@router.get("/", response_model=List[CompanyRead])
async def list_companies():
    return await get_companies(prisma)
