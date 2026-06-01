from sqlalchemy import create_engine, Column, String, Float, DateTime, Integer
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
from app.config import settings

engine = create_engine(settings.database_url, connect_args={"check_same_thread": False} if settings.database_url.startswith("sqlite") else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class RawDocument(Base):
    """Store OCR processing results"""
    __tablename__ = "raw_documents"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    image_path = Column(String, unique=True, index=True)
    extracted_text = Column(String)
    full_text = Column(String)
    confidence = Column(Float, default=0.0)
    processing_status = Column(String, default="success")
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f"<RawDocument(id={self.id}, filename={self.filename}, confidence={self.confidence})>"


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create tables
Base.metadata.create_all(bind=engine)
