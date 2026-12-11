
async function loadDashboard() {
    try {
        const [summaryResponse, featuresResponse] = await Promise.all([
            fetch("/analytics/summary"),
            fetch("/analytics/features")
        ]);

        if (!summaryResponse.ok || !featuresResponse.ok) {
            throw new Error("Unable to retrieve analytics data");
        }

        const summary = await summaryResponse.json();
        const features = await featuresResponse.json();

        // Update statistics cards
        document.getElementById("total-reviews").textContent =
            summary.total_reviews;

        document.getElementById("recommended").textContent =
            summary.recommended;

        document.getElementById("not-recommended").textContent =
            summary.not_recommended;

        document.getElementById("recommendation-rate").textContent =
            `${summary.recommendation_rate}%`;

        // Generate charts
        createRecommendationChart(summary);
        createSentimentChart(features);
        createScoreChart(features);

    } catch (error) {
        console.error("Dashboard error:", error);

        document.getElementById("dashboard-error").textContent =
            "Unable to load dashboard. Please check your login and try again.";
    }
}


// Recommendation distribution
function createRecommendationChart(summary) {
    new Chart(document.getElementById("recommendationChart"), {
        type: "doughnut",
        data: {
            labels: ["Recommended", "Not Recommended"],
            datasets: [{
                data: [
                    summary.recommended,
                    summary.not_recommended
                ],
                backgroundColor: ["#22c55e", "#ef4444"]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}


// Feature sentiment breakdown
function createSentimentChart(features) {
    new Chart(document.getElementById("sentimentChart"), {
        type: "bar",
        data: {
            labels: features.map(item => item.feature),
            datasets: [
                {
                    label: "Positive",
                    data: features.map(item => item.positive),
                    backgroundColor: "#22c55e"
                },
                {
                    label: "Neutral",
                    data: features.map(item => item.neutral),
                    backgroundColor: "#eab308"
                },
                {
                    label: "Negative",
                    data: features.map(item => item.negative),
                    backgroundColor: "#ef4444"
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                x: { stacked: true },
                y: {
                    stacked: true,
                    beginAtZero: true,
                    ticks: { precision: 0 }
                }
            }
        }
    });
}


// Average sentiment scores
function createScoreChart(features) {
    new Chart(document.getElementById("scoreChart"), {
        type: "bar",
        data: {
            labels: features.map(item => item.feature),
            datasets: [{
                label: "Average Sentiment Score",
                data: features.map(item => item.average_score),
                backgroundColor: features.map(item =>
                    item.average_score > 0 ? "#22c55e" :
                    item.average_score < 0 ? "#ef4444" :
                    "#eab308"
                )
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    min: -1,
                    max: 1
                }
            }
        }
    });
}

document.addEventListener("DOMContentLoaded", loadDashboard);
