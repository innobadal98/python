from fastapi import FastAPI
from app.database.connection import init_db
from app.routes import company_routes, category_routes, product_routes

app = FastAPI(title= "this is fast api application")

app.include_router(company_routes.router)
app.include_router(category_routes.router)
app.include_router(product_routes.router)

@app.on_event("startup")
def on_start():
    init_db()