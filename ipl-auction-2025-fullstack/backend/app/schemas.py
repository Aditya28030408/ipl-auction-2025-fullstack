from __future__ import annotations
from pydantic import BaseModel

class PlayerOut(BaseModel):
    id: int
    name: str
    role: str
    base_price: float
    rating: float
    sold: bool
    class Config: from_attributes = True

class TeamCreate(BaseModel):
    name: str
    budget: float

class TeamOut(BaseModel):
    id: int
    name: str
    budget: float
    is_ai: bool
    class Config: from_attributes = True

class BidIn(BaseModel):
    team_id: int
    player_id: int
    amount: float

class BidOut(BaseModel):
    team_id: int
    amount: float
    team_name: str

class SaleOut(BaseModel):
    player: PlayerOut
    team: TeamOut
    amount: float
