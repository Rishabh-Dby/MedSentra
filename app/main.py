from fastapi import FastAPI

app = FastAPI(
    title="MedSentra API",
    description=("Agentic AI-powered pharmaceutical safety investigation platform."),
    version="0.1.0",
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "application": "MedSentra",
    }
