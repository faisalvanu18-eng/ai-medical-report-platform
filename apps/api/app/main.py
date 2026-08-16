from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.reports import router as reports_router


app = FastAPI(
    title="AI Medical Report Intelligence Platform API",
    version="0.1.0",
    description="Backend API foundation for the AI Medical Report Intelligence Platform.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(reports_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "api",
    }


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "AI Medical Report Intelligence Platform API",
        "status": "running",
    }