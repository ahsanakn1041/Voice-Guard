from fastapi import FastAPI

app = FastAPI(title="VOICE GUARD API")


@app.get("/health")
def health() -> dict:
    """Return a simple status so Docker and CI can check the service."""
    return {"status": "ok"}
