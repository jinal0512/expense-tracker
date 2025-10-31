const form = document.getElementById('expense-form');
const transactionsBody = document.getElementById('transactions-body');
const totalBalance = document.getElementById('total-balance');
const totalIncome = document.getElementById('total-income');
const totalExpense = document.getElementById('total-expense');

let transactions = JSON.parse(localStorage.getItem('transactions')) || [];

function updateDashboard() {
  transactionsBody.innerHTML = '';

  let income = 0, expense = 0;

  transactions.forEach(tx => {
    const row = document.createElement('tr');
    row.innerHTML = `
      <td>${tx.date}</td>
      <td>${tx.category}</td>
      <td>${tx.description}</td>
      <td style="color:${tx.amount >= 0 ? 'green' : 'red'};">${parseFloat(tx.amount).toFixed(2)}</td>
    `;
    transactionsBody.appendChild(row);

    if (tx.amount >= 0) income += parseFloat(tx.amount);
    else expense += parseFloat(tx.amount);
  });

  totalIncome.textContent = `${income.toFixed(2)}`;
  totalExpense.textContent = `${Math.abs(expense).toFixed(2)}`;
  totalBalance.textContent = `${(income + expense).toFixed(2)}`;
}

form.addEventListener('submit', (e) => {
  e.preventDefault();

  const newTx = {
    date: document.getElementById('date').value,
    category: document.getElementById('category').value,
    description: document.getElementById('description').value,
    amount: parseFloat(document.getElementById('amount').value)
  };

  transactions.push(newTx);
  localStorage.setItem('transactions', JSON.stringify(transactions));
  form.reset();
  updateDashboard();
});

// Initial render
updateDashboard();
