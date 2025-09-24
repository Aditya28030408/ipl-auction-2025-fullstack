from __future__ import annotations
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import players, teams, auction

Base.metadata.create_all(bind=engine)

app = FastAPI(title="IPL Auction 2025 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(players.router)
app.include_router(teams.router)
app.include_router(auction.router)

@app.get("/")
def root():
    return {"ok": True, "service": "IPL Auction 2025 API"}
