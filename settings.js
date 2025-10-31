const toggle = document.getElementById('darkModeToggle');

toggle.addEventListener('change', function () {
  if (this.checked) {
    document.body.style.backgroundColor = '#121212';
    document.body.style.color = '#eee';
    document.querySelector('.settings-page').style.backgroundColor = '#1e1e1e';
  } else {
    document.body.style.backgroundColor = '#f0f2f5';
    document.body.style.color = '#333';
    document.querySelector('.settings-page').style.backgroundColor = '#fff';
  }
});

// Optional: You can use localStorage to remember the user's dark mode preference.
