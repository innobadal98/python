from fastapi import FastAPI
from app.routes import company_routes, product_routes, category_routes
from app.config.database import connect_db, disconnect_db

app = FastAPI(title = "server is created")

app.include_router(company_routes.router)
app.include_router(category_routes.router)
app.include_router(product_routes.router)

@app.on_event("startup")
async def startup():
    await connect_db()

@app.on_event("shutdown")
async def shutdown():
    await disconnect_db()