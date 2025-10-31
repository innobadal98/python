from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from app.service.file_service import process_csv, export_data, add_record
from app.schema.data_schema import RecordCreate
from prisma import Prisma
from fastapi.responses import FileResponse

router = APIRouter(prefix="/data", tags=["Data Operations"])


@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Invalid file format. Upload a CSV.")
    count = await process_csv(file)
    return {"message": f"Successfully imported {count} records"}

@router.post("/add")
async def add_data(payload: RecordCreate):
    record = await add_record(payload)
    return record


@router.get("/export")
async def download_data(limit: int = Query(None)):
    file_path = await export_data(limit)
    return FileResponse(
        path=file_path,
        filename=file_path.split("/")[-1],  # actual filename
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
