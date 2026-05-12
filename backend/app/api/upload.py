
from fastapi import APIRouter, File, UploadFile
from pathlib import Path
from app.config import settings

router = APIRouter(tags=["upload"])

@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    """Upload an image file"""
    # Ensure upload directory exists
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    
    # Save file to uploads directory
    file_path = settings.upload_dir / file.filename
    contents = await file.read()
    
    with open(file_path, "wb") as f:
        f.write(contents)
    
    return {
        "filename": file.filename,
        "filepath": str(file_path),
        "size": len(contents),
        "message": "Image uploaded successfully"
    }
