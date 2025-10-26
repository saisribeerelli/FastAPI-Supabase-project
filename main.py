from fastapi import FastAPI, UploadFile, File
from services.supabase_service import upload_to_supabase
import os

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "FastAPI + Supabase server is running!"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    file_location = f"temp_{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())

    result = upload_to_supabase(file_location)
    os.remove(file_location)  # clean up temp file
    return {"status": "success", "result": result}
