import { createTeam, nextPlayer, placeBid, finalize, getTeam } from './api.js';

const elCreate = document.getElementById('create-team');
const elTeamStatus = document.getElementById('team-status');
const elTeamName = document.getElementById('team-name');
const elTeamBudget = document.getElementById('team-budget');

const sectionAuction = document.getElementById('auction');
const playerCard = document.getElementById('player-card');
const bidAmount = document.getElementById('bid-amount');
const btnBid = document.getElementById('place-bid');
const btnFinalize = document.getElementById('finalize');
const bidsDiv = document.getElementById('bids');
const teamInfo = document.getElementById('team-info');

let team = null;
let currentPlayer = null;

elCreate.addEventListener('click', async () => {
  try {
    const name = elTeamName.value.trim();
    const budget = Number(elTeamBudget.value || 0);
    if (!name || budget <= 0) throw new Error('Enter team name and budget');
    team = await createTeam(name, budget);
    elTeamStatus.textContent = `Team created: ${team.name} (₹${team.budget.toLocaleString()})`;
    sectionAuction.classList.remove('hidden');
    await loadNextPlayer();
    await refreshTeam();
  } catch (e) {
    elTeamStatus.textContent = e.message;
  }
});

async function loadNextPlayer() {
  currentPlayer = await nextPlayer();
  if (!currentPlayer) {
    playerCard.innerHTML = '<p>Auction finished!</p>';
    return;
  }
  playerCard.innerHTML = `
    <h3>${currentPlayer.name}</h3>
    <p>Role: ${currentPlayer.role}</p>
    <p>Base Price: ₹${currentPlayer.base_price.toLocaleString()}</p>
    <p>Rating: ${currentPlayer.rating}</p>
  `;
  bidsDiv.innerHTML = '';
  bidAmount.value = Math.max(currentPlayer.base_price, 1000000);
}

async function refreshTeam() {
  if (!team) return;
  team = await getTeam(team.id);
  teamInfo.innerHTML = `<strong>${team.name}</strong> &nbsp; Budget Left: ₹${Number(team.budget).toLocaleString()}`;
}

btnBid.addEventListener('click', async () => {
  if (!team || !currentPlayer) return;
  try {
    const bids = await placeBid(team.id, currentPlayer.id, Number(bidAmount.value));
    bidsDiv.innerHTML = '<h4>Top Bids</h4>' + bids.map(b => `<div>₹${b.amount.toLocaleString()} – <em>${b.team_name}</em></div>`).join('');
  } catch (e) {
    alert(e.message);
  }
});

btnFinalize.addEventListener('click', async () => {
  if (!currentPlayer) return;
  try {
    const sale = await finalize(currentPlayer.id);
    alert(`SOLD! ${sale.player.name} to ${sale.team.name} for ₹${sale.amount.toLocaleString()}`);
    await refreshTeam();
    await loadNextPlayer();
  } catch (e) {
    alert(e.message);
  }
});
