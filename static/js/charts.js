// Chart management
const chartInstances = {};

// Color schemes for charts
const colorSchemes = {
    primary: [
        'rgba(37, 99, 235, 0.8)',
        'rgba(59, 130, 246, 0.8)',
        'rgba(96, 165, 250, 0.8)',
        'rgba(147, 197, 253, 0.8)',
        'rgba(191, 219, 254, 0.8)'
    ],
    success: [
        'rgba(16, 185, 129, 0.8)',
        'rgba(52, 211, 153, 0.8)',
        'rgba(110, 231, 183, 0.8)',
        'rgba(167, 243, 208, 0.8)',
        'rgba(209, 250, 229, 0.8)'
    ],
    mixed: [
        'rgba(37, 99, 235, 0.8)',
        'rgba(16, 185, 129, 0.8)',
        'rgba(245, 158, 11, 0.8)',
        'rgba(239, 68, 68, 0.8)',
        'rgba(139, 92, 246, 0.8)',
        'rgba(236, 72, 153, 0.8)',
        'rgba(20, 184, 166, 0.8)',
        'rgba(251, 146, 60, 0.8)'
    ]
};

function getColors(count, scheme = 'mixed') {
    const colors = colorSchemes[scheme];
    const result = [];
    for (let i = 0; i < count; i++) {
        result.push(colors[i % colors.length]);
    }
    return result;
}

function createChartContainer(chartId, title) {
    const container = document.createElement('div');
    container.className = 'chart-container';
    container.innerHTML = `
        <div class="chart-header">
            <h3>${title}</h3>
            <button class="delete-chart-btn" onclick="deleteChart('${chartId}')" title="Delete this chart">×</button>
        </div>
        <canvas id="${chartId}"></canvas>
    `;
    return container;
}

function renderChart(chartData) {
    const container = createChartContainer(chartData.id, chartData.title);
    const chartsContainer = document.getElementById('chartsContainer');
    
    if (!chartsContainer) {
        console.error('Charts container not found');
        return;
    }
    
    chartsContainer.appendChild(container);
    
    const ctx = document.getElementById(chartData.id);
    if (!ctx) return;
    
    const labels = chartData.data.map(item => item.label);
    const values = chartData.data.map(item => item.value);
    const colors = getColors(values.length);
    
    let chartConfig;
    
    if (chartData.type === 'pie') {
        chartConfig = {
            type: 'pie',
            data: {
                labels: labels,
                datasets: [{
                    data: values,
                    backgroundColor: colors,
                    borderColor: '#fff',
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 15,
                            font: {
                                size: 12
                            }
                        }
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                const label = context.label || '';
                                const value = context.parsed || 0;
                                const total = context.dataset.data.reduce((a, b) => a + b, 0);
                                const percentage = ((value / total) * 100).toFixed(1);
                                return `${label}: ${value} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        };
    } else if (chartData.type === 'line') {
        chartConfig = {
            type: 'line',
            data: {
                labels: labels,
                datasets: [{
                    label: chartData.title,
                    data: values,
                    borderColor: colors[0],
                    backgroundColor: colors[0].replace('0.8', '0.1'),
                    tension: 0.4,
                    fill: true,
                    borderWidth: 3,
                    pointRadius: 4,
                    pointHoverRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        };
    } else { // bar chart
        chartConfig = {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: chartData.title,
                    data: values,
                    backgroundColor: colors,
                    borderColor: colors.map(c => c.replace('0.8', '1')),
                    borderWidth: 2,
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        };
    }
    
    // Destroy existing chart if it exists
    if (chartInstances[chartData.id]) {
        chartInstances[chartData.id].destroy();
    }
    
    // Create new chart
    chartInstances[chartData.id] = new Chart(ctx, chartConfig);
}

function deleteChart(chartId) {
    if (confirm('Are you sure you want to delete this chart?')) {
        // Destroy chart instance
        if (chartInstances[chartId]) {
            chartInstances[chartId].destroy();
            delete chartInstances[chartId];
        }
        
        // Remove chart container
        const canvas = document.getElementById(chartId);
        if (canvas && canvas.parentElement) {
            canvas.parentElement.remove();
        }
    }
}

async function loadCharts() {
    try {
        const response = await fetch('/api/charts');
        const data = await response.json();
        
        const chartsContainer = document.getElementById('chartsContainer');
        if (!chartsContainer) return;
        
        // Clear existing charts
        chartsContainer.innerHTML = '';
        Object.values(chartInstances).forEach(chart => chart.destroy());
        
        if (data.charts && data.charts.length > 0) {
            data.charts.forEach(chart => renderChart(chart));
        } else {
            chartsContainer.innerHTML = `
                <div class="chart-container">
                    <div class="chart-placeholder">
                        <p>📊 No data uploaded yet</p>
                        <p style="font-size: 0.9rem; margin-top: 10px;">Upload an Excel file to see your charts here</p>
                    </div>
                </div>
            `;
        }
    } catch (error) {
        console.error('Error loading charts:', error);
    }
}

// Charts will be loaded manually, not automatically
// Call loadCharts() explicitly when needed

