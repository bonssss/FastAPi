from fastapi import FastAPI, HTTPException, Depends, Request
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime
import random

# from . import models
import models
from database import SessionLocal, engine

from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:5500"] for safety
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class SpinRequest(BaseModel):
    user_id: str

prizes = ["10 Coins", "Free Item", "Try Again", "Discount Voucher"]

@app.post("/spin")
def spin_wheel(data: SpinRequest, request: Request, db: Session = Depends(get_db)):
    user_ip = request.client.host  # capture IP address

    # Check for existing records
    user_exists = db.query(models.Spin).filter(models.Spin.user_id == data.user_id).first()
    ip_exists = db.query(models.Spin).filter(models.Spin.ip_address == user_ip).first()

    # Block only if BOTH exist
    if user_exists and ip_exists:
        raise HTTPException(
            status_code=400,
            detail="Both this user_id and IP have already spun!"
        )

    # Spin is allowed
    result = random.choice(prizes)
    
    # Update existing record if user_id exists, else create new
    if user_exists:
        user_exists.has_spun = True
        user_exists.prize = result
        user_exists.spun_at = datetime.utcnow()
    elif ip_exists:
        ip_exists.has_spun = True
        ip_exists.prize = result
        ip_exists.spun_at = datetime.utcnow()
    else:
        new_spin = models.Spin(
            user_id=data.user_id,
            ip_address=user_ip,
            prize=result,
            has_spun=True,
            spun_at=datetime.utcnow()
        )
        db.add(new_spin)

    db.commit()
    return {"prize": result, "message": f"🎉 Congrats! You won {result}!"}
