from fastapi import APIRouter, File, UploadFile, Depends
from sqlalchemy.orm import Session
from pathlib import Path
from datetime import datetime
from app.config import settings
from app.services.ocr_service import extract_text
from app.utils.image_preprocessing import preprocess_image, get_raw_image
from app.database import RawDocument, get_db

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


@router.post("/extract")
async def extract_text_endpoint(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Complete OCR extraction pipeline:
    1. Accept uploaded image
    2. Save to uploads directory
    3. Preprocess image
    4. Run OCR extraction
    5. Store results in database
    6. Return structured JSON response
    """
    try:
        # Ensure upload directory exists
        settings.upload_dir.mkdir(parents=True, exist_ok=True)
        
        # Save uploaded file
        file_path = settings.upload_dir / file.filename
        contents = await file.read()
        
        with open(file_path, "wb") as f:
            f.write(contents)
        
        # Run OCR on preprocessed image
        ocr_result = extract_text(str(file_path))
        
        # Store in database
        raw_doc = RawDocument(
            filename=file.filename,
            image_path=str(file_path),
            extracted_text=ocr_result.get("full_text", ""),
            full_text=ocr_result.get("full_text", ""),
            confidence=ocr_result.get("confidence", 0.0),
            processing_status=ocr_result.get("status", "success"),
            created_at=datetime.utcnow()
        )
        db.add(raw_doc)
        db.commit()
        db.refresh(raw_doc)
        
        # Return comprehensive response
        return {
            "document_id": raw_doc.id,
            "filename": file.filename,
            "filepath": str(file_path),
            "ocr_result": ocr_result,
            "database_stored": True,
            "timestamp": raw_doc.created_at.isoformat()
        }
        
    except Exception as e:
        return {
            "error": str(e),
            "status": "failed"
        }
