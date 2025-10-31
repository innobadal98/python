from fastapi import FastAPI
from app.routes import data_routes
from prisma import Prisma

app = FastAPI(title="File Handling with Prisma ORM")

db = Prisma()

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

app.include_router(data_routes.router)
