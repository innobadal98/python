from sqlalchemy.orm import session
from app.models.company import Company
from app.schema.company_schema import CompanyCreate, CompanyRead
from fastapi import HTTPException

def create_company(db:session, company_in:CompanyCreate):
    existing = db.query(Company).filter(Company.name==company_in.name).first()

    if existing:
        raise HTTPException(status_code=400, detail="comany alrady exists")
    
    company = Company(**company_in.dict())
    db.add(company)
    db.commit()
    db.refresh(company)
    return company

def get_company(db:session):
    return db.query(Company).all()