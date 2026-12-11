from fastapi import FastAPI
from app.routes.analytics import router as analytics_router
from app.routes.prediction import router as prediction_router
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi import Request
from fastapi.responses import FileResponse, RedirectResponse

import os

from fastapi import Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware

from app.auth import authenticate_user

app = FastAPI(

    title="E-commerce Recommendation API",
    description="Machine learning API for customer recommendation predicition",
    version="1.0.0"
)

app.add_middleware(
    SessionMiddleware,
    secret_key=os.environ["SESSION_SECRET"],
    max_age=3600,
    same_site="lax",
    https_only=False
)
app.include_router(prediction_router)
app.include_router(analytics_router)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/login")
def login_page():
    return FileResponse("app/templates/login.html")


@app.post("/login")
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):
    if authenticate_user(username, password):
        request.session["authenticated"] = True

        return RedirectResponse(
            url="/",
            status_code=303
        )

    return RedirectResponse(
        url="/login?error=1",
        status_code=303
    )

@app.get("/")
def homepage(request: Request):

    if not request.session.get("authenticated"):
        return RedirectResponse(
            url="/login",
            status_code=303
        )

    return FileResponse("app/templates/index.html")

@app.post("/logout")
def logout(request: Request):
    request.session.clear()

    return RedirectResponse(
        url="/login",
        status_code=303
    )

@app.get("/health")
def health_check():
    return {

        "status": "healthy"
    }

@app.get("/model-info")
def model_info():
    return {

        "model": "Linear SVC",
        "accuracy": 0.896,
        "macro_f1": 0.84,
        "macro_recall": 0.8743,
        "test_samples":4528
    }

@app.get("/dashboard")
def dashboard_page(request: Request):
    if not request.session.get("authenticated"):
        return RedirectResponse(url="/login", status_code=303)

    return FileResponse("app/templates/dashboard.html")