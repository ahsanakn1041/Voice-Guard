# Backend

FastAPI service for VOICE GUARD.

## Run with Docker

From the repository root: `docker compose up --build`. The API is on http://localhost:8000 and the health check is http://localhost:8000/health.

## Run the checks

```
pip install -r requirements-dev.txt
ruff check .
pytest --cov=app --cov-report=term-missing
```

The same checks run in GitHub Actions on every pull request (see `.github/workflows/ci.yml`).

## Layout

- `app/main.py`: the FastAPI app and the `/health` endpoint
- `tests/`: pytest unit tests
- `Dockerfile`: image used by Docker Compose
