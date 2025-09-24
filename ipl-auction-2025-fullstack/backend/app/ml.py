from __future__ import annotations
from typing import Dict

ROLE_PRIORITY = {
    "All-rounder": 1.15,
    "Bowler": 1.05,
    "Batsman": 1.00,
    "Wicket-keeper": 1.02,
}

def ai_bid_suggestion(*, player_rating: float, base_price: float, remaining_budget: float, need_factor: float = 1.0) -> float:
    quality = (player_rating / 100.0)
    bid = base_price * (1.0 + 1.8 * quality * need_factor)
    cap = remaining_budget * 0.25
    return float(max(base_price, min(bid, cap)))

def role_need_factor(role_counts: Dict[str, int]) -> Dict[str, float]:
    total = sum(role_counts.values()) or 1
    out = {}
    for role, n in role_counts.items():
        scarcity = max(0.8, 1.4 - (n / max(1.0, total/4)))
        out[role] = scarcity
    return out
