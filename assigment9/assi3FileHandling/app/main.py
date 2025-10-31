from fastapi import FastAPI
from app.routes import data_routes
from prisma import Prisma
from app.core.connect import db

app = FastAPI(title="File Handling with Prisma ORM")

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

app.include_router(data_routes.router)
