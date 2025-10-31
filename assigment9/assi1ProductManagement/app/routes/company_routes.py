from fastapi import APIRouter, Depends
from app.crud.company_crud import create_company, get_company
from app.schema.company_schema import CompanyCreate, CompanyRead
from sqlalchemy.orm import session
from app.dependencies import get_db


router = APIRouter(prefix="/company", tags=["companies"])

@router.post("/", response_model=CompanyRead)
def add_company(payload:CompanyCreate, db:session = Depends(get_db)):
    return create_company(db, payload)

@router.get("/", response_model=list[CompanyRead])
def list_company(db:session=Depends(get_db)):
    return get_company(db)

