from app.schema.category_schema import CategoryCreate, CategoryRead
from fastapi import HTTPException
from sqlalchemy.orm import session
from app.models.category import Category

def create_category(db:session, category_in:CategoryCreate):
    existing = db.query(Category).filter(Category.name==category_in.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    
    category = Category(**category_in.dict())

    db.add(category)
    db.commit()
    db.refresh(category)

    return category

def get_category(db:session):
    return db.query(Category).all()