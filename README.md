# CommerceAI | E-commerce review analysis

A shopper writes “The fabric feels lovely, but the fit is too tight.” Would they recommend the product? Which features did they like?

CommerceAI answers those questions separately. A trained classifier predicts whether the shopper would recommend the product. VADER scores the sentiment around features such as material, sizing and comfort. The dashboard summarises saved reviews in SQLite.

## Follow a review through the application

1. [FastAPI validates the input](app/schemas.py) and [checks the session](app/routes/prediction.py) for `POST /predict`.
2. The [recommendation service](app/services/model_service.py) combines the title and review. It passes the text, character count, word count and average word length to the model.
3. The [sentiment service](app/services/sentiment_service.py) analyses the review text for individual product features.
4. The [database layer](app/database.py) stores the result. The [dashboard](app/static/dashboard.js) reads aggregate data from `/analytics/summary` and `/analytics/features`.

## Run locally

Use a trusted trained pipeline at `models/recommendation_model.pkl` compatible with the [input columns](app/services/preprocesssing.py). The application loads it at import time, including during API tests.

From the repository root in Bash, run the following commands. The password prompt sets a local demo password for this shell.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export SESSION_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
export ADMIN_USERNAME=demo
read -rs -p "Choose a demo password: " ADMIN_PASSWORD
export ADMIN_PASSWORD
python -c "from app.database import init_db; init_db()"
python -m uvicorn app.main:app --reload
```

Open [the login page](http://127.0.0.1:8000/login), sign in as `demo` and try the example above. Open [the dashboard](http://127.0.0.1:8000/dashboard) to inspect the saved results. Use fictional reviews because the app stores submitted text.

## Testing and limitations

Stop the server and run `python -m pytest tests/test_api.py` in the same shell to check health and unauthenticated access.

The [functional test log](docs/functional_testing.md) records five passes and one partial pass. VADER labelled “The price is reasonable” as neutral when the tester expected positive. This matters when interpreting the dashboard because understated praise can be counted as neutral.
