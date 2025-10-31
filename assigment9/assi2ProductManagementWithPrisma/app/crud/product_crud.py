from prisma import Prisma
from app.schema.product_schema import ProductCreate,ProductRead
from fastapi import HTTPException

async def create_product(db:Prisma, product_in:ProductCreate):

    existing = await db.product.find_first(where={"name":product_in.name})

    if existing :
        raise HTTPException(status_code=400, detail="product is already listed")
    
    product = await db.product.create(
        data = {
            "name": product_in.name,
            "description": product_in.description,
            "price": product_in.price,
            # "categoryId":product_in.category_id,
            # "companyId":product_in.company_id
            "category": {"connect":{"id": product_in.category_id}},
            "company": {"connect":{"id": product_in.company_id}}
        }
    )
    return ProductRead(
        id=product.id,
        name=product.name,
        description=product.description,
        price=product.price,
        company_id=product.companyId,
        category_id=product.categoryId,
    )

async def search_products(db: Prisma, q: str = None, company_id: int = None, skip: int = 0, limit: int = 50):
    filters = {}
    if q:
        filters["OR"] = [
            {"name": {"contains": q, "mode": "insensitive"}},
            {"description": {"contains": q, "mode": "insensitive"}},
        ]
    if company_id:
        filters["companyId"] = company_id

    return await db.product.find_many(
        where=filters,
        skip=skip,
        take=limit,
        include={"company": True, "category": True},
    )