from fastapi import FastAPI

from app.auth import router as auth_router

app = FastAPI(title="VOICE GUARD API")
app.include_router(auth_router)


@app.get("/health")
def health() -> dict:
    """Return a simple status so Docker and CI can check the service."""
    return {"status": "ok"}
