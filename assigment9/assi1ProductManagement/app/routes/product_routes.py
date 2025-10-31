from sqlalchemy.orm import session
from fastapi import APIRouter, Depends, Query
from app.dependencies import get_db
from app.models.product import Product
from app.schema.product_schema import ProductCreate, ProductRead
from app.crud.product_crud import create_product, get_product, search_product

router = APIRouter(prefix="/product", tags=["product"])

@router.post("/", response_model=ProductRead)
def add_product(payload: ProductCreate, db:session = Depends(get_db)):
    return create_product(db, payload)

@router.get("/", response_model=list[ProductRead])
def list_product(db:session = Depends(get_db)):
    return get_product(db)

@router.get("/search", response_model=list[ProductRead])
def find_product(db:session = Depends(get_db), q:str = Query(None)):
    return search_product(db, q)
