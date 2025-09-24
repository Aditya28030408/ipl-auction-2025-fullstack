const API = 'http://127.0.0.1:8000';

export async function createTeam(name, budget) {
  const r = await fetch(`${API}/teams`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name, budget: Number(budget) })
  });
  if (!r.ok) throw new Error((await r.json()).detail || 'Failed to create team');
  return r.json();
}

export async function getTeam(teamId) {
  const r = await fetch(`${API}/teams/${teamId}`);
  if (!r.ok) throw new Error('Team not found');
  return r.json();
}

export async function nextPlayer() {
  const r = await fetch(`${API}/players/next`);
  return r.json();
}

export async function placeBid(team_id, player_id, amount) {
  const r = await fetch(`${API}/auction/bid`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ team_id, player_id, amount: Number(amount) })
  });
  if (!r.ok) throw new Error((await r.json()).detail || 'Bid failed');
  return r.json();
}

export async function finalize(player_id) {
  const r = await fetch(`${API}/auction/sell?player_id=${player_id}`, { method: 'POST' });
  if (!r.ok) throw new Error((await r.json()).detail || 'Finalize failed');
  return r.json();
}
