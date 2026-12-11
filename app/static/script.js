console.log("JavaScript loaded successfully");

const form = document.getElementById("prediction-form");

const result = document.getElementById("result");

const recommendation = document.getElementById("recommendation");

const predictionValue = document.getElementById("prediction-value");

form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const title = document.getElementById("title").value;

    const reviewText = document.getElementById("review_text").value;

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

    const data = await response.json();

    console.log(data);

    result.hidden = false;

    recommendation.textContent = data.recommendation;

    predictionValue.textContent = "Prediction value: " + data.prediction;

    result.hidden = false;

    result.style.display = "block";

    result.scrollIntoView({ behavior: "smooth"});

});