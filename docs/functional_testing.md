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