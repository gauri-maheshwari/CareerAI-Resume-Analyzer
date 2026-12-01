
from fastapi import FastAPI
from backend.routes.analysis_routes import router as analysis_router

app = FastAPI(
    title="CareerAI API",
    description="AI-powered Resume Analysis and Career Intelligence API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "success": True,
        "message": "Welcome to CareerAI API!",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(
    analysis_router,
    prefix="/api/v1",
    tags=["Resume Analysis"]
)
