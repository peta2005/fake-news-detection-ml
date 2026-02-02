function fakeRealChart(fakeCount, realCount) {
    const ctx = document.getElementById('fakeRealChart').getContext('2d');

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Fake News', 'Real News'],
            datasets: [{
                label: 'Prediction Count',
                data: [fakeCount, realCount],
                backgroundColor: ['#dc3545', '#28a745']
            }]
        },
        options: {
            responsive: true
        }
    });
}

function predictionTrendChart(labels, values) {
    const ctx = document.getElementById('trendChart').getContext('2d');

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Predictions Over Time',
                data: values,
                fill: false,
                borderColor: '#007bff'
            }]
        }
    });
}
