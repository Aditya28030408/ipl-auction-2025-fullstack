from __future__ import annotations
import os
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from .database import Base, engine, SessionLocal
from . import models

load_dotenv()
DEFAULT_BUDGET = float(os.getenv("DEFAULT_BUDGET", "100000000"))
AI_TEAMS = int(os.getenv("AI_TEAMS", "3"))

PLAYERS = [
    {"name":"Virat Kohli","role":"Batsman","base_price":20000000,"rating":92},
    {"name":"Rohit Sharma","role":"Batsman","base_price":18000000,"rating":88},
    {"name":"Jasprit Bumrah","role":"Bowler","base_price":22000000,"rating":94},
    {"name":"Hardik Pandya","role":"All-rounder","base_price":20000000,"rating":89},
    {"name":"MS Dhoni","role":"Wicket-keeper","base_price":15000000,"rating":86},
    {"name":"Rashid Khan","role":"Bowler","base_price":17000000,"rating":90},
    {"name":"Shubman Gill","role":"Batsman","base_price":16000000,"rating":87},
    {"name":"Andre Russell","role":"All-rounder","base_price":19000000,"rating":88},
    {"name":"Pat Cummins","role":"Bowler","base_price":18000000,"rating":89},
    {"name":"Rishabh Pant","role":"Wicket-keeper","base_price":17000000,"rating":85},
]

def seed():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()
    try:
        if db.query(models.Player).count() == 0:
            for p in PLAYERS:
                db.add(models.Player(**p))
            db.commit()
            print(f"Seeded {len(PLAYERS)} players")
        if db.query(models.Team).filter(models.Team.is_ai == True).count() < AI_TEAMS:
            existing = db.query(models.Team).filter(models.Team.is_ai == True).count()
            for i in range(existing, AI_TEAMS):
                db.add(models.Team(name=f"AI Team {i+1}", budget=DEFAULT_BUDGET, is_ai=True))
            db.commit()
            print(f"Ensured {AI_TEAMS} AI teams exist")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
    print("Done.")
