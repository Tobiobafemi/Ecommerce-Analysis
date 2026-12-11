from fastapi import FastAPI
from app.routes.prediction import router as prediction_router
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(

    title="E-commerce Recommendation API",
    description="Machine learning API for customer recommendation predicition",
    version="1.0.0"
)

app.include_router(prediction_router)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def homepage():
    return FileResponse("app/templates/index.html")
    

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