from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from .. import models, schemas

router = APIRouter(prefix="/players", tags=["players"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/next", response_model=schemas.PlayerOut | None)
def next_player(db: Session = Depends(get_db)):
    p = db.query(models.Player).filter(models.Player.sold == False).order_by(models.Player.id.asc()).first()
    return p
