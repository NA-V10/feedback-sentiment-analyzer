async function loadChartData() {
    const res = await fetch("/chart-data");
    return await res.json();
}

loadChartData().then(data => {
    // PIE CHART
    new Chart(document.getElementById("pieChart"), {
        type: "pie",
        data: {
            labels: data.labels,
            datasets: [{
                data: data.counts,
                backgroundColor: ["#4ade80", "#f87171", "#facc15"]
            }]
        }
    });

    // BAR CHART
    new Chart(document.getElementById("barChart"), {
        type: "bar",
        data: {
            labels: data.labels,
            datasets: [{
                label: "Count",
                data: data.counts,
                backgroundColor: ["#4ade80", "#f87171", "#facc15"]
            }]
        },
        options: {
            scales: {
                y: { beginAtZero: true }
            }
        }
    });
});
