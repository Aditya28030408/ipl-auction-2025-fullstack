from __future__ import annotations
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from .. import models, schemas

router = APIRouter(prefix="/teams", tags=["teams"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("", response_model=schemas.TeamOut)
def create_team(payload: schemas.TeamCreate, db: Session = Depends(get_db)):
    exists = db.query(models.Team).filter(models.Team.name == payload.name).first()
    if exists:
        raise HTTPException(status_code=400, detail="Team name already exists")
    t = models.Team(name=payload.name, budget=float(payload.budget), is_ai=False)
    db.add(t); db.commit(); db.refresh(t)
    return t

@router.get("/{team_id}", response_model=schemas.TeamOut)
def get_team(team_id: int, db: Session = Depends(get_db)):
    t = db.query(models.Team).get(team_id)
    if not t: raise HTTPException(status_code=404, detail="Team not found")
    return t
