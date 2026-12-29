import os
from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI(
    title="Cloud DevOps Demo API",
    description="A small FastAPI service used to demonstrate an end-to-end AWS DevOps pipeline.",
    version="1.0.0",
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "Cloud DevOps pipeline is working!",
        "environment": os.getenv("APP_ENV", "local"),
        "version": os.getenv("APP_VERSION", "dev"),
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/version")
def version() -> dict[str, str]:
    return {"version": os.getenv("APP_VERSION", "dev")}
