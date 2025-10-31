from sqlalchemy import or_, func
from sqlalchemy.orm import session
from app.models.product import Product
from app.schema.product_schema import ProductCreate, ProductRead
from fastapi import HTTPException

def create_product(db:session, product_in:ProductCreate):

    existing = db.query(Product).filter(Product.name==product_in.name).first()

    if existing :
        raise HTTPException(status_code=400, detail="Product already exists")
    
    product = Product(**product_in.dict())

    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_product(db:session):
    return db.query(Product).all()

def search_product(db:session, q:str=None):
    query = db.query(Product)
    
    if q:
        q = f"%{q.lower()}%"
        query = query.filter(
            or_(
                func.lower(Product.name).like(q),
                func.lower(Product.description).like(q)
            )
        )

    return query.all()