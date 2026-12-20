# Architecture

## Repository layout

```
CodeKids-CRM/
├── backend/          FastAPI app (container/src/codekids_crm_backend)
├── frontend/         Vue 3 + TypeScript + Vite app (container/src)
├── db/               MongoDB image and compose file
├── traefik/          Reverse proxy
├── _compose/dev/     Compose file that includes all services
├── _ci/, ci.py       Typer CLI: `ci.py dev start|stop|use`
├── secret/dev/       Local secrets (not committed)
├── bruno/            Bruno API collections
└── document/         Specs, diagrams, and this wiki
```

## Request flow

```
Browser ──► Traefik :80
             ├── /api/backend/*  ──► backend (FastAPI :8000) ──► MongoDB (coredb)
             └── /*              ──► frontend (Vite)
```

The frontend and backend share one origin (`localhost`), so the session cookie is sent automatically and there is no CORS setup.

## Backend layout

`backend/container/src/codekids_crm_backend/`

| Folder | Purpose |
|---|---|
| `main.py` | Creates the FastAPI app and includes every router |
| `core/` | App settings (`BASE_PATH`, `APPLICATION_MODE`), config, the Mongo connection |
| `pkg/` | Shared utilities: auth gates, hashing, secret loading. See [Shared helpers](shared-helpers.md) |
| `app_user/` | Users and Google login |
| `cookie_session/` | Login sessions stored in MongoDB |
| `dev_tools/` | Dev-only endpoints, mounted only when `APPLICATION_MODE=DEV` |
| `customers/`, `contact_sessions/`, `class_forms/` | Older modules that still use the `routers.py` / `repository.py` style |

New modules follow the layered layout described in [Backend conventions](backend-conventions.md), as `app_user/` and `cookie_session/` do:

```
<module>/
├── <module>_router.py       HTTP only
├── <module>_handler.py      business rules + custom exceptions
└── db/
    ├── <module>_schema.py   TypedDict for the Mongo document
    └── <module>_collection.py   database reads and writes
```

## MongoDB collections

| Collection | Owner | Document |
|---|---|---|
| `app_user` | `UserCollection` | `UserSchema`: `user_id`, `display_name`, `emails[]`, `role`, `permissions[]`, `status`, `created_time` |
| `cookie_session` | `CookieSessionCollection` | `CookieSessionSchema`: `hashed_session_id`, `user_id` |

For the business data model, see the [ER diagram](../er.MD).
