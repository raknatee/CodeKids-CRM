# Backend conventions

- Collection classes own direct database operations. Give reads, inserts, updates, and deletes named methods focused on persistence.
- Handlers (`*_handler.py`) own business rules and coordinate collection calls. Keep related steps together in the handler and extract a helper when it improves readability.
- Handlers never raise `HTTPException` or import anything from FastAPI. When a rule fails, raise a custom exception defined for that module, such as `UserNotFoundError`.
- Routers (`*_router.py`) handle HTTP concerns only: read headers, cookies, and request data, check authentication and authorization, call the handler, and turn the handler's custom exceptions into `HTTPException`s. Keep business logic out of routers.
- Gates (`*_gate` functions, such as `api_key_gate`) check one thing about a request, such as an API key. When the check passes, a gate returns `None`; when it fails, the gate raises `HTTPException` itself. Gates are the one exception to the rule that only routers raise `HTTPException`. Routers call gates before calling handlers.
- Follow the cookie session example in [the handler](backend/container/src/codekids_crm_backend/cookie_session/cookie_session_handler.py) and [the collection](backend/container/src/codekids_crm_backend/cookie_session/db/cookie_session_collection.py). `CookieSessionHandler.create_cookie_session` generates and hashes the token, calls `CookieSessionCollection.add_cookie_session_doc` to insert the document, and returns the session details.

# Backend testing

- Do not write tests for `*_router.py`, either unit or integration.
- Test handlers and the layers below them, such as collections and `pkg` utilities. Assert on return values and on the custom exceptions that handlers raise.

# Shared helpers: use these instead of writing your own

Before you add a new utility, check this list. If a helper here fits, use it.

## Backend (`backend/container/src/codekids_crm_backend/`)

- **Current user from the session cookie:** call `get_user_gate(request)` from `pkg/auth_helper/user_gate.py` at the start of any router endpoint that needs a logged-in user. It returns the `PublicUser`, or raises 401 when the cookie is missing or the session is unknown. See `who_am_i_endpoint` in `app_user/app_user_router.py`.
- **API key check:** call `api_key_gate(key)` from `pkg/auth_helper/api_key_auth.py` for machine-to-machine endpoints. It raises 401 when the key is wrong.
- **Database access:** get the database with `get_database()` from `core/db.py`, and get a collection inside a collection class (`get_database()["<name>"]`). Do not create your own `MongoClient`.
- **Secrets:** read Docker secret files with `load_secret(Path("/run/secrets/<file>"))` from `pkg/secret_loader`. It caches the value and raises `SecretNotFound` when the file is missing.
- **Hashing tokens:** hash session IDs and other tokens with `hash_function` from `pkg/crypto/hash_func.py` before you store them. Compare hashes or secrets with `hash_verify` (constant time), never with `==`.
- **Sessions:** create a session with `CookieSessionHandler.create_cookie_session`, and look up a session's user with `CookieSessionHandler.get_user_id`. Do not query the `cookie_session` collection directly.
- **Users:** get, create, and look up users through `AppUserHandler` in `app_user/app_user_handler.py`, and return `PublicUser` to clients.
- **Route paths:** prefix every route with `BASE_PATH` from `core/app_setting.py`.
- **Dev-only endpoints:** put them in `dev_tools/`. `main.py` mounts that router only when `APPLICATION_MODE == "DEV"`, so they never reach production.

## Frontend (`frontend/container/src/`)

- **Calling the backend:** use `callAPI(path, method, payload, onSuccess, onFail)` from `pkg/apiHelper.ts` instead of calling `fetch` directly. Pass `null` as the payload for requests with no body, such as GET.
- **Adding pages:** give each page folder its own route file, such as `pages/me/meRouter.ts`, and spread it into `routes` in `router.ts`.
