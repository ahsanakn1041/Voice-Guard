# Contributing to VOICE GUARD

## Branches

- `main` always works and is protected.
- Create a branch for each Jira card, named `member/feature`, for example `ayesha/login-page` or `shakeel/upload-api`.
- Delete the branch after the pull request is merged.

## Commits

- Write short messages in the present tense, for example "Add upload endpoint".
- Put the Jira key in the pull request title, for example "SCRUM-17 Add Docker Compose setup".

## Pull requests

1. Push your branch and open a pull request into `main`.
2. Fill in the pull request template.
3. Wait for the CI checks (lint and tests) to pass.
4. Ask a teammate to review. Fix the comments.
5. Merge with a squash merge, then move the Jira card to Done.

## Definition of done

- The code is reviewed and merged through a pull request.
- CI checks pass.
- The feature works with the Docker setup.
- Unit tests exist and pass.
- The Jira card is moved to Done.

## Code style

- Python is checked with ruff. Run `ruff check .` from the `backend` folder before pushing.
- Do not commit datasets, audio files, model weights or `.env` files.
