# Getting started

## Requirements

- Docker Desktop
- Python 3.14 and [PDM](https://pdm-project.org/) (for the `ci.py` helper)
- [Bruno](https://www.usebruno.com/) (optional, for calling the API by hand)

## 1. Install the CLI helper

From the repo root:

```bash
pdm install
```

## 2. Add the dev secrets

Docker Compose reads secrets from `secret/dev/`. Ask a teammate for these files; they are not committed.

| File | Used by |
|---|---|
| `mongo_db_user.txt` | MongoDB root user, backend |
| `mongo_db_password.txt` | MongoDB root password, backend |
| `google_login.json` | Google OAuth client, downloaded from Google Cloud Console (the backend reads the `"web"` key) |
| `jwt_secret.txt` | Still mounted, but no longer used since JWT auth was removed |

Inside the containers they appear at `/run/secrets/<file>`.

## 3. Start and stop the stack

```bash
pdm run python ci.py dev start
pdm run python ci.py dev stop
```

This runs `_compose/dev/docker-compose.dev.all.yaml`, which includes:

| Service | Folder | Notes |
|---|---|---|
| `traefik` | `traefik/` | Reverse proxy on port 80 (dashboard on 8080) |
| `frontend` | `frontend/` | Vue + Vite, served at `http://localhost/` |
| `backend` | `backend/` | FastAPI, served at `http://localhost/api/backend/...` |
| `coredb` | `db/` | MongoDB, also exposed on `localhost:27017` |

Source folders are bind-mounted, so code changes reload without rebuilding. Rebuild only after changing dependencies.

API docs (Swagger): `http://localhost/api/backend/docs`

## 4. Log in during development

Login requires a user record whose email matches your Google account. In dev mode (`APPLICATION_MODE=DEV`, set in `backend/dev.Dockerfile`) the backend exposes helper endpoints:

| Endpoint | What it does |
|---|---|
| `POST /api/backend/dev_tool/add_demo_user` `{"email": "..."}` | Creates an ADMIN user with that email |
| `POST /api/backend/dev_tool/force_login` `{"email": "..."}` | Sets a `session_id` cookie for that user without Google |

Both are in the Bruno collection under `bruno/CRM-dev-tools/`. After `add_demo_user`, sign in at `http://localhost/login` with Google, then open `http://localhost/me` to see who you are logged in as.

These endpoints are never mounted in production (`prod.Dockerfile` sets `APPLICATION_MODE=PROD`).

## Troubleshooting

- **VS Code "Attach to container" fails:** the compose files use a named volume for `/root/.vscode-server`. Do not change it to a bind mount; on Docker Desktop that breaks VS Code's token write.
