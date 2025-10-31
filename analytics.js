// Sample data (replace with backend API calls later)
const transactions = JSON.parse(localStorage.getItem('transactions')) || [];

// Summary Calculation
let income = 0, expense = 0;
const categoryTotals = {};
const monthlyTotals = {};

transactions.forEach(tx => {
  const amt = parseFloat(tx.amount);
  const date = new Date(tx.date);
  const monthKey = `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}`;

  // Income/Expense Summary
  if (amt >= 0) income += amt;
  else expense += amt;

  // Category Totals
  if (!categoryTotals[tx.category]) categoryTotals[tx.category] = 0;
  categoryTotals[tx.category] += amt;

  // Monthly Totals
  if (!monthlyTotals[monthKey]) monthlyTotals[monthKey] = 0;
  monthlyTotals[monthKey] += amt;
});

// Inject Summary
document.getElementById('income').textContent = `$${income.toFixed(2)}`;
document.getElementById('expense').textContent = `$${Math.abs(expense).toFixed(2)}`;
document.getElementById('balance').textContent = `$${(income + expense).toFixed(2)}`;

// Render Pie Chart (Category breakdown)
const categoryChart = new Chart(document.getElementById('categoryChart'), {
  type: 'pie',
  data: {
    labels: Object.keys(categoryTotals),
    datasets: [{
      data: Object.values(categoryTotals).map(v => Math.abs(v)),
      backgroundColor: [
        '#FF6384', '#36A2EB', '#FFCE56', '#9CCC65', '#FF7043', '#AB47BC', '#29B6F6'
      ]
    }]
  },
  options: {
    responsive: true,
    plugins: {
      legend: { position: 'bottom' }
    }
  }
});

// Render Bar Chart (Monthly breakdown)
const monthlyChart = new Chart(document.getElementById('monthlyChart'), {
  type: 'bar',
  data: {
    labels: Object.keys(monthlyTotals),
    datasets: [{
      label: 'Monthly Expense',
      data: Object.values(monthlyTotals).map(v => Math.abs(v)),
      backgroundColor: '#42A5F5'
    }]
  },
  options: {
    responsive: true,
    scales: {
      y: { beginAtZero: true }
    }
  }
});
