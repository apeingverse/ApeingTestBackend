from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text  # <-- add this import
from app.db.session import SessionLocal
from app.api import farcaster



app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root(db: Session = Depends(get_db)):
    # wrap the SQL in text(...)
    result = db.execute(text("SELECT NOW()")).scalar()
    return {"db_time": str(result)}

app.include_router(farcaster.router)