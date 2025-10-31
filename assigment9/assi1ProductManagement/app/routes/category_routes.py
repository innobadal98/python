from fastapi import APIRouter, Depends
from app.schema.category_schema import CategoryCreate, CategoryRead
from app.dependencies import get_db
from app.crud.category_crud import create_category, get_category
from sqlalchemy.orm import session

router = APIRouter(prefix="/category", tags=["category routes"])

@router.post("/", response_model=CategoryRead)
def add_category(payload:CategoryCreate, db:session=Depends(get_db)):
    return create_category(db, payload)

@router.get("/", response_model=list[CategoryRead])
def list_category(db:session=Depends(get_db)):
    return get_category(db)