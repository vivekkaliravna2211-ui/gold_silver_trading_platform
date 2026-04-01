let chart;
let priceData = [];
let labels = [];

async function getPrices() {
    try {
        const res = await fetch("http://127.0.0.1:8000/market/prices");
        const data = await res.json();

        // Update UI
        document.getElementById("gold1g").innerText = data.gold_1g.toFixed(2);
        document.getElementById("gold10g").innerText = data.gold_10g.toFixed(2);
        document.getElementById("silver1g").innerText = data.silver_1g.toFixed(2);
        document.getElementById("silver10g").innerText = data.silver_10g.toFixed(2);

        // Add data for chart (gold price)
        const time = new Date().toLocaleTimeString();
        labels.push(time);
        priceData.push(data.gold_1g);

        // Keep last 10 points
        if (labels.length > 10) {
            labels.shift();
            priceData.shift();
        }

        updateChart();

    } catch (error) {
        console.error(error);
    }
}

function updateChart() {
    if (!chart) {
        const ctx = document.getElementById("priceChart").getContext("2d");

        chart = new Chart(ctx, {
            type: "line",
            data: {
                labels: labels,
                datasets: [{
                    label: "Gold Price (1g)",
                    data: priceData,
                    borderWidth: 2
                }]
            }
        });
    } else {
        chart.data.labels = labels;
        chart.data.datasets[0].data = priceData;
        chart.update();
    }
}

// Start
getPrices();
setInterval(getPrices, 1200000);

// let chart;

// async function loadData(range = "1d") {
//     try {
//         const res = await fetch(`http://127.0.0.1:8000/market/history?range=${range}`);
//         const data = await res.json();

//         const labels = [];
//         const goldPrices = [];

//         // Example structure: data.rates[date].XAU
//         for (let date in data.rates) {
//             labels.push(date);
//             goldPrices.push(data.rates[date].XAU);
//         }

//         updateChart(labels, goldPrices);

//     } catch (error) {
//         console.error(error);
//     }
// }

// function updateChart(labels, data) {
//     const ctx = document.getElementById("priceChart").getContext("2d");

//     if (!chart) {
//         chart = new Chart(ctx, {
//             type: "line",
//             data: {
//                 labels: labels,
//                 datasets: [{
//                     label: "Gold Price (XAU)",
//                     data: data,
//                     borderWidth: 2,
//                     tension: 0.3
//                 }]
//             },
//             options: {
//                 responsive: true
//             }
//         });
//     } else {
//         chart.data.labels = labels;
//         chart.data.datasets[0].data = data;
//         chart.update();
//     }
// }

// // Default load
// loadData("1m");