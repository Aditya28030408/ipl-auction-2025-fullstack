from __future__ import annotations
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from .. import models, schemas, ml

router = APIRouter(prefix="/auction", tags=["auction"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

def _highest_bid(db: Session, player_id: int):
    return db.query(models.Bid).filter(models.Bid.player_id == player_id).order_by(models.Bid.amount.desc()).first()

@router.post("/bid", response_model=list[schemas.BidOut])
def place_bid(payload: schemas.BidIn, db: Session = Depends(get_db)):
    player = db.query(models.Player).get(payload.player_id)
    team = db.query(models.Team).get(payload.team_id)
    if not player or player.sold: raise HTTPException(status_code=400, detail="Invalid player or already sold")
    if not team or team.budget < payload.amount: raise HTTPException(status_code=400, detail="Team not found or insufficient budget")
    if payload.amount < player.base_price: raise HTTPException(status_code=400, detail="Bid must be >= base price")

    b = models.Bid(player_id=player.id, team_id=team.id, amount=float(payload.amount))
    db.add(b); db.commit()

    ai_teams = db.query(models.Team).filter(models.Team.is_ai == True).all()
    for ai in ai_teams:
        sales = db.query(models.Sale).filter(models.Sale.team_id == ai.id).all()
        role_counts = {"Batsman":0,"Bowler":0,"All-rounder":0,"Wicket-keeper":0}
        for s in sales:
            pl = db.query(models.Player).get(s.player_id)
            if pl: role_counts[pl.role] = role_counts.get(pl.role,0)+1
        need_factor = ml.role_need_factor(role_counts).get(player.role, 1.0)
        ai_amt = ml.ai_bid_suggestion(player_rating=player.rating, base_price=player.base_price, remaining_budget=ai.budget, need_factor=need_factor)
        highest = _highest_bid(db, player.id)
        min_next = max(player.base_price, (highest.amount if highest else player.base_price) * 1.05)
        if ai_amt >= min_next and ai_amt <= ai.budget:
            b2 = models.Bid(player_id=player.id, team_id=ai.id, amount=float(ai_amt))
            db.add(b2); db.commit()

    bids = db.query(models.Bid, models.Team.name).join(models.Team, models.Team.id == models.Bid.team_id).filter(models.Bid.player_id == player.id).order_by(models.Bid.amount.desc()).limit(5).all()
    return [{"team_id": r.Bid.team_id, "amount": r.Bid.amount, "team_name": r.name} for r in bids]

@router.post("/sell", response_model=schemas.SaleOut)
def finalize_sale(player_id: int, db: Session = Depends(get_db)):
    player = db.query(models.Player).get(player_id)
    if not player or player.sold: raise HTTPException(status_code=400, detail="Invalid player or already sold")
    best = db.query(models.Bid, models.Team).join(models.Team, models.Team.id == models.Bid.team_id).filter(models.Bid.player_id == player.id).order_by(models.Bid.amount.desc()).first()
    if not best: raise HTTPException(status_code=400, detail="No bids to finalize")
    bid, team = best.Bid, best.Team
    if team.budget < bid.amount: raise HTTPException(status_code=400, detail="Winning team lacks budget")
    team.budget -= bid.amount
    player.sold = True
    sale = models.Sale(player_id=player.id, team_id=team.id, amount=bid.amount)
    db.add(sale); db.commit(); db.refresh(player); db.refresh(team)
    return {"player": player, "team": team, "amount": bid.amount}
