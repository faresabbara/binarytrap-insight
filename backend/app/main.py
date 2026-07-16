from fastapi import FastAPI

from app.routes.analyze import router as analyze_router

app = FastAPI(
    title="BinaryTrap Insight API",
    description="AI-powered SOC Analyst backend",
    version="0.1.0"
)

app.include_router(analyze_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to BinaryTrap Insight API"
    }