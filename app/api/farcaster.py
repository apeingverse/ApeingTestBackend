from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime, timedelta, timezone
import secrets

from app.db.session import SessionLocal

router = APIRouter(prefix="/farcaster", tags=["Farcaster"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/nonce")
def create_nonce(db: Session = Depends(get_db)):
    """
    Generate a nonce and store it in DB with a 5-minute expiry.
    """
    nonce = secrets.token_hex(16)  # 32-char random hex string
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=5)

    insert_sql = text("""
        INSERT INTO farcaster_nonce (nonce, expires_at)
        VALUES (:nonce, :expires_at)
        RETURNING nonce, expires_at
    """)

    row = db.execute(insert_sql, {"nonce": nonce, "expires_at": expires_at}).fetchone()
    db.commit()

    if not row:
        raise HTTPException(status_code=500, detail="Could not create nonce")

    return {"nonce": row.nonce, "expires_at": row.expires_at.isoformat()}