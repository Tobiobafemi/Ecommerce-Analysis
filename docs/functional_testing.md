# CommerceAI - Functional Testing

## 1. Testing Objective

The purpose of functional testing is to verify that
CommerceAI operates as intended and meets its functional
requirements.

Testing was conducted to evaluate the integration between
the frontend, FastAPI backend and trained machine learning
model.

The tests also assessed input validation, prediction
outputs, error handling and the overall behaviour of
the application.

## 2. Testing Environment

- Operating System: macOS
- Development Environment: Visual Studio Code
- Browser: Google Chrome
- Backend Framework: FastAPI
- Frontend: HTML, CSS and JavaScript
- Server: Uvicorn
- Testing Method: Manual functional testing
- Application URL: http://127.0.0.1:8000

## 3. Functional Test Cases

The following test cases were conducted to assess
the functionality and reliability of the application.

### FT01 - Positive Review Prediction

- Objective: Verify that the application correctly
  processes a positive customer review.
- Review Title: Great Product
- Customer Review: I genuinely loved the dress, it
  fits so perfectly and the sizing is great
- Expected Result: Recommended (1)
- Actual Result: Recommended (1)
- Status: PASS

**Testing Evidence:**

![Positive review prediction](screenshots/positive-review.png)


## Feature-Level Sentiment Analysis Testing

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| SA01 | Mixed customer review | Identify positive and negative product features | Material and sizing classified as positive; price classified as negative | Pass |
| SA02 | Positive customer review | Recommended prediction and positive feature sentiments | Recommended prediction; five positive features and neutral price sentiment | Partial Pass |
| SA03 | Negative customer review | Not Recommended prediction and negative feature sentiments | All six features classified as negative | Pass |
| SA04 | Empty customer review | Display validation message and hide previous results | Validation message displayed and previous results hidden | Pass |
| SA05 | Unmentioned product features | Display Not mentioned and N/A scores | Unmentioned features correctly displayed | Pass |
| SA06 | Consecutive review submissions | Update results without duplicating feature cards | Previous results replaced with new results | Pass |

### Identified Limitation

During positive review testing, the phrase "The price is reasonable" was classified as neutral rather than positive. This demonstrates a limitation in the sentiment analysis system's ability to recognise subtle positive expressions.

Future improvements could include domain-specific sentiment vocabulary or a more context-aware sentiment analysis model.

### Testing Summary

Six functional test scenarios were evaluated. Five passed successfully, while one partially passed due to a sentiment classification limitation. The recommendation prediction, feature-level sentiment analysis, dynamic result rendering and input validation operated as expected in the observed tests.
