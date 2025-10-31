import pandas as pd
from prisma import Prisma
from app.schema.data_schema import RecordCreate
from app.core.connect import db


async def process_csv(file):
    df = pd.read_csv(file.file)
    records = df.to_dict(orient="records")

    count = 0
    for rec in records:
        await db.record.create(data={
            "name": rec["name"],
            "email": rec["email"],
            "age": int(rec["age"])
        })
        count += 1
    return count


async def add_record(payload: RecordCreate):
    record = await db.record.create(data=payload.model_dump())
    return record


async def export_data(limit=None):
    records = await db.record.find_many(take=limit)
    df = pd.DataFrame(records)
    file_path = "exported_data.xlsx"
    df.to_excel(file_path, index=False)
    return file_path
