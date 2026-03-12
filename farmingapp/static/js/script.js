// Include Chart.js via CDN in HTML: <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

// Modal functionality
function showModal(id) {
  document.getElementById(id).style.display = 'block';
}

function closeModal(id) {
  document.getElementById(id).style.display = 'none';
}

// Confirmation dialog
function confirmAction(message, callback) {
  if (confirm(message)) {
    callback();
  }
}

// Dynamic search/filter for tables
function filterTable(inputId, tableId) {
  const input = document.getElementById(inputId);
  const filter = input.value.toUpperCase();
  const table = document.getElementById(tableId);
  const rows = table.getElementsByTagName('tr');

  for (let i = 1; i < rows.length; i++) {
    const cells = rows[i].getElementsByTagName('td');
    let match = false;
    for (let j = 0; j < cells.length; j++) {
      if (cells[j].innerHTML.toUpperCase().indexOf(filter) > -1) {
        match = true;
        break;
      }
    }
    rows[i].style.display = match ? '' : 'none';
  }
}

// Form validation
function validateForm(formId) {
  const form = document.getElementById(formId);
  const inputs = form.querySelectorAll('input[required]');
  let valid = true;
  inputs.forEach(input => {
    if (!input.value.trim()) {
      input.style.borderColor = 'red';
      valid = false;
    } else {
      input.style.borderColor = '#4CAF50';
    }
  });
  return valid;
}

// Alert notifications
function showAlert(message, type = 'info') {
  const alertDiv = document.createElement('div');
  alertDiv.className = `alert alert-${type}`;
  alertDiv.innerHTML = message;
  document.body.appendChild(alertDiv);
  setTimeout(() => alertDiv.remove(), 3000);
}

// Live weather update (mock)
function updateWeather() {
  // Simulate API call
  setInterval(() => {
    document.getElementById('weather-info').innerText = `Current Temp: ${Math.floor(Math.random() * 30) + 10}°C`;
  }, 5000);
}

// Chart example (using Chart.js)
function renderChart(canvasId, data) {
  const ctx = document.getElementById(canvasId).getContext('2d');
  new Chart(ctx, {
    type: 'line',
    data: {
      labels: data.labels,
      datasets: [{
        label: 'Crop Yield',
        data: data.values,
        borderColor: '#4CAF50',
        backgroundColor: 'rgba(76, 175, 80, 0.2)',
      }]
    }
  });
}

// Initialize on load
document.addEventListener('DOMContentLoaded', function() {
  updateWeather();
  // Example: renderChart('yield-chart', { labels: ['Jan', 'Feb', 'Mar'], values: [10, 20, 30] });
});