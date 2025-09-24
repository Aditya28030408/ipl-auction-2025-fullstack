# IPL Auction 2025 – Full‑Stack (FastAPI + SQLite + ML + Vanilla JS)

A complete IPL Auction 2025 simulator with:
- **Backend:** FastAPI, SQLite (SQLAlchemy), Pydantic
- **ML/AI:** heuristic + model scaffold for AI bidding
- **Frontend:** Vanilla HTML/CSS/JS
- **Features:** Player pool, budgets, live bidding, team rosters, persistence

## Quickstart
### Backend
```bash
cd backend
python -m venv .venv && . .venv/Scripts/activate   # mac/linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.seed
uvicorn app.main:app --reload
```
API: http://127.0.0.1:8000

### Frontend
Open `frontend/index.html` in your browser.
