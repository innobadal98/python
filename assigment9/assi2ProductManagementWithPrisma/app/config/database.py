from prisma import Prisma

prisma = Prisma()

async def connect_db():
    await prisma.connect()
    print("database connected")

async def disconnect_db():
    await prisma.disconnect()

