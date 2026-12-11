console.log("JavaScript loaded successfully");

const form = document.getElementById("prediction-form");

const result = document.getElementById("result");

const recommendation = document.getElementById("recommendation");

const predictionValue = document.getElementById("prediction-value");

const predictionDescription = document.getElementById("prediction-description");

const analyseButton = document.getElementById("analyse-button");

const loadingMessage = document.getElementById("loading-message");

const errorMessage = document.getElementById("error-message");

const sentimentSection = document.getElementById("sentiment-section");

const featureResults = document.getElementById("feature-results");

const positiveInsights = document.getElementById("positive-insights");

const negativeInsights = document.getElementById("negative-insights");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const title = document.getElementById("title").value.trim();

    const reviewText = document.getElementById("review_text").value.trim();

    errorMessage.hidden = true;

    if (reviewText === "") {
        errorMessage.textContent = "Please enter a customer review.";
        errorMessage.hidden = false;
        result.hidden = true;
        sentimentSection.hidden = true;
        return;
    }
    analyseButton.disabled = true;

    analyseButton.textContent = "Analysing Review...";

    loadingMessage.hidden = false;

    result.hidden = true;
    sentimentSection.hidden = true;

    try {

        console.log(title);
        console.log(reviewText);

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                title: title,
                review_text: reviewText
            })

        });

        if (!response.ok) {
            throw new Error("Prediction request failed");
        }

        const data = await response.json();

        console.log(data);

        console.log("Sentiment section:", sentimentSection);

        console.log("Feature sentiment:", data.feature_sentiment);

        recommendation.textContent = data.recommendation;

        predictionValue.textContent = `Prediction value: ${data.prediction}`;

        result.classList.remove("positive", "negative");

        if (data.prediction === 1) {

            result.classList.add("positive");

            predictionDescription.textContent =
                "The model predicts that this customer would recommend the product.";

        } else if (data.prediction === 0) {

            result.classList.add("negative");

            predictionDescription.textContent =
                "The model predicts that this customer would not recommend the product.";

        } else {

            throw new Error("Invalid prediction received");

        }

        featureResults.innerHTML = "";

        const positiveFeatures = [];
        const negativeFeatures = [];

        for (const [feature, details] of Object.entries(data.feature_sentiment)) {

            const featureCard = document.createElement("div");

            featureCard.className = "feature-card";

            const score = details.score === null
                ? "N/A"
                : details.score.toFixed(4);

            const featureName = document.createElement("h3");
            featureName.textContent = feature;

            const sentimentLabel = document.createElement("p");
            sentimentLabel.className = "sentiment-label";
            sentimentLabel.textContent = details.sentiment;

            const scoreLabel = document.createElement("p");
            scoreLabel.className = "sentiment-score";
            scoreLabel.textContent = `Score: ${score}`;

            featureCard.append(featureName, sentimentLabel, scoreLabel);

            featureResults.appendChild(featureCard);

            if (details.sentiment === "Positive") {
                featureCard.classList.add("positive");
                positiveFeatures.push(feature);
            }

            else if (details.sentiment === "Negative") {
                featureCard.classList.add("negative");
                negativeFeatures.push(feature);
            }
        }

        positiveInsights.textContent =
            positiveFeatures.length > 0
                ? `Product strengths: ${positiveFeatures.join(", ")}`
                : "No positive features identified.";

        negativeInsights.textContent =
            negativeFeatures.length > 0
                ? `Areas for improvement: ${negativeFeatures.join(", ")}`
                : "No negative features identified.";

        result.hidden = false;

        sentimentSection.hidden = false;


        result.scrollIntoView({ behavior: "smooth" });

    } catch (error) {
        console.error("Prediction error:", error);

        errorMessage.textContent =
            "Unable to analyse your review. Please try again.";

        errorMessage.hidden = false;
        result.hidden = true;
        sentimentSection.hidden = true;

    } finally {

        analyseButton.disabled = false;

        analyseButton.textContent = "Analyse Review";

        loadingMessage.hidden = true;

    }

});