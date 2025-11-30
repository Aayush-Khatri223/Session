// Dummy data for Kathmandu-1 to Kathmandu-10
const constituencies = [
  {
    name: 'Kathmandu-1',
    rankings: [
      { politician_name: 'Amit Shrestha', votes: 12000, party: 'Party A' },
      { politician_name: 'Bina Karki', votes: 11500, party: 'Party B' },
      { politician_name: 'Chandra Lama', votes: 9000, party: 'Party C' }
    ]
  },
  {
    name: 'Kathmandu-2',
    rankings: [
      { politician_name: 'Dinesh Thapa', votes: 13000, party: 'Party B' },
      { politician_name: 'Elina Gurung', votes: 11000, party: 'Party A' },
      { politician_name: 'Firoz Shah', votes: 9500, party: 'Party C' }
    ]
  },
  {
    name: 'Kathmandu-3',
    rankings: [
      { politician_name: 'Gita Shrestha', votes: 14000, party: 'Party C' },
      { politician_name: 'Hari Basnet', votes: 12000, party: 'Party A' },
      { politician_name: 'Indra Khadka', votes: 10000, party: 'Party B' }
    ]
  },
  {
    name: 'Kathmandu-4',
    rankings: [
      { politician_name: 'Jaya Shahi', votes: 12500, party: 'Party A' },
      { politician_name: 'Kiran Rai', votes: 12300, party: 'Party B' },
      { politician_name: 'Laxmi Tamang', votes: 9800, party: 'Party C' }
    ]
  },
  {
    name: 'Kathmandu-5',
    rankings: [
      { politician_name: 'Manoj Shrestha', votes: 15000, party: 'Party B' },
      { politician_name: 'Nisha Singh', votes: 13500, party: 'Party A' },
      { politician_name: 'Om Prasad', votes: 12000, party: 'Party C' }
    ]
  },
  {
    name: 'Kathmandu-6',
    rankings: [
      { politician_name: 'Puja Lama', votes: 11000, party: 'Party C' },
      { politician_name: 'Qazi Shah', votes: 10500, party: 'Party B' },
      { politician_name: 'Ramesh Karki', votes: 10000, party: 'Party A' }
    ]
  },
  {
    name: 'Kathmandu-7',
    rankings: [
      { politician_name: 'Sita Gurung', votes: 16000, party: 'Party A' },
      { politician_name: 'Tara Shrestha', votes: 14000, party: 'Party B' },
      { politician_name: 'Umesh Basnet', votes: 12000, party: 'Party C' }
    ]
  },
  {
    name: 'Kathmandu-8',
    rankings: [
      { politician_name: 'Vijay Lama', votes: 15500, party: 'Party C' },
      { politician_name: 'Wati Rai', votes: 15000, party: 'Party B' },
      { politician_name: 'Xena Shrestha', votes: 14500, party: 'Party A' }
    ]
  },
  {
    name: 'Kathmandu-9',
    rankings: [
      { politician_name: 'Yogesh Shah', votes: 17000, party: 'Party B' },
      { politician_name: 'Zara Karki', votes: 16000, party: 'Party A' },
      { politician_name: 'Aarav Shrestha', votes: 15000, party: 'Party C' }
    ]
  },
  {
    name: 'Kathmandu-10',
    rankings: [
      { politician_name: 'Bishal Gurung', votes: 18000, party: 'Party A' },
      { politician_name: 'Chhaya Singh', votes: 17500, party: 'Party B' },
      { politician_name: 'Deepak Lama', votes: 16000, party: 'Party C' }
    ]
  }
];

// Render cards
function renderConstituencies() {
  const container = document.querySelector('.container');
  container.innerHTML = '';
  constituencies.forEach(constituency => {
    const card = document.createElement('div');
    card.className = 'card';
    card.innerHTML = `<h2>${constituency.name}</h2>`;
    constituency.rankings.forEach(ranking => {
      card.innerHTML += `
        <div class="ranking">
          <span class="politician">${ranking.politician_name}</span>
          <span class="votes">${ranking.votes} votes</span>
          <span class="party">${ranking.party}</span>
        </div>
      `;
    });
    container.appendChild(card);
  });
}

document.addEventListener('DOMContentLoaded', renderConstituencies);

// In future, replace 'constituencies' with API data for integration.
