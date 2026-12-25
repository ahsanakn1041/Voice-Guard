# VOICE GUARD: Urdu Deepfake Voice Detector

VOICE GUARD is a final year project at UMT that detects deepfake and synthetic voice notes in Urdu. Users upload or record a voice note and get a verdict (genuine, likely synthetic or inconclusive), a confidence score, a timeline of suspicious segments, an Urdu transcript and a scam check.

Built with React, FastAPI, PostgreSQL and PyTorch.

[![CI](https://github.com/ahsanakn1041/Voice-Guard/actions/workflows/ci.yml/badge.svg)](https://github.com/ahsanakn1041/Voice-Guard/actions/workflows/ci.yml)

## Team

- Ahsan Rashid (group lead)
- Ayesha Irfan
- Shakeel Ahmed

Supervisor: Hareem Aslam. Co-supervisor: Osama Tariq.

## Repository layout

| Folder | Purpose |
|---|---|
| `frontend/` | React web app (user and admin pages) |
| `backend/` | FastAPI service, tests and Dockerfile |
| `ml/` | Dataset preparation, training and evaluation code |
| `docs/` | Project documents, sprint minutes and design files |
| `.github/` | Pull request template and GitHub Actions workflow |

## Getting started

Requirements: Docker Desktop and Git.

1. Clone the repository: `git clone https://github.com/ahsanakn1041/Voice-Guard.git`
2. Copy the example environment file: `cp .env.example .env`
3. Start the development environment: `docker compose up --build`
4. Open http://localhost:8000/health. It should return `{"status": "ok"}`.

## Running the tests

Without Docker, from the `backend` folder:

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check .
pytest
```

On Windows, activate with `.venv\\Scripts\\activate` instead.

## Branching and pull requests

- `main` is protected. Nobody pushes to it directly.
- Work happens on branches named `member/feature`, for example `ahsan/docker-compose`.
- Every change goes through a pull request that names its Jira card (SCRUM-number).
- A pull request needs a passing CI run before it is merged.
- Keep pull requests small to avoid merge conflicts.

See CONTRIBUTING.md for the full rules.

## Project management

The product backlog and sprints are kept in Jira (space VOICE GUARD, key SCRUM). The team talks on Slack and works in Scrum sprints of about three weeks.

| Sprint | Dates |
|---|---|
| Sprint 1 | 6 November to 27 November 2026 |
| Sprint 2 | 4 December to 25 December 2026 |
| Sprint 3 | 1 January to 22 January 2027 |
