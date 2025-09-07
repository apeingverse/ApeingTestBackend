# app/models/farcaster_nonce.py
from sqlalchemy import Column, String, DateTime, Boolean
from sqlalchemy.sql import func
from app.db.session import Base
import uuid

class FarcasterNonce(Base):
    __tablename__ = "farcaster_nonce"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    nonce = Column(String, nullable=False, unique=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=False)
    used = Column(Boolean, default=False)