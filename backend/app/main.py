from typing import Dict

from fastapi import FastAPI

app = FastAPI(
    title="AI Knowledge Assistant API",
    description="Backend API for the AI Knowledge Assistant application.",
    version="0.1.0",
)


@app.get("/")
def read_root() -> Dict[str, str]:
    """Return basic information about the API."""
    return {"message": "AI Knowledge Assistant API"}


@app.get("/health")
def health_check() -> Dict[str, str]:
    """Return the current health status of the API."""
    return {"status": "healthy"}