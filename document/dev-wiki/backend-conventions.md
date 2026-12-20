# Backend conventions

Every backend module is split into three layers. Each layer has one job.

```
Router  ──calls──►  Handler  ──calls──►  Collection  ──►  MongoDB
(HTTP)              (business rules)     (persistence)
```

## Collections (`db/*_collection.py`)

- Own all direct database operations for one Mongo collection.
- Give each read, insert, update, and delete a named method focused on persistence, such as `get_user_doc_by_email` or `add_cookie_session_doc`.
- Return documents or `None`. No business rules here.
- Get the collection with `get_database()["<name>"]`.

## Handlers (`*_handler.py`)

- Own business rules and coordinate collection calls. Keep related steps together; extract a helper when it improves readability.
- **Never** raise `HTTPException` or import anything from FastAPI.
- When a rule fails, raise a custom exception defined for that module, for example `UserNotFoundError` or `UserDeactivatedError`. Give each module a base error (such as `AppUserError`) for its exceptions to inherit from.
- Return safe-to-share types. For example, `AppUserHandler` returns `PublicUser`, never `UserSchema` with `protected_password`.

## Routers (`*_router.py`)

- Handle HTTP concerns only: read headers, cookies, and the request body; check authentication and authorization; call the handler.
- Turn the handler's custom exceptions into `HTTPException`s.
- No business logic.
- Prefix every path with `BASE_PATH` (`/api/backend`).
- Include the router in `main.py`.

## Gates (`*_gate` functions)

- A gate checks one thing about a request, such as an API key or a session cookie.
- When the check fails, the gate raises `HTTPException` itself. Gates are the one exception to "only routers raise `HTTPException`".
- Routers call gates before calling handlers.
- The written rule says a gate returns `None` when the check passes. `get_user_gate` currently returns the logged-in `PublicUser` instead, so this rule needs a decision.

## Reference example

`cookie_session/` is the model to copy:

- [`cookie_session_handler.py`](../../backend/container/src/codekids_crm_backend/cookie_session/cookie_session_handler.py): `CookieSessionHandler.create_cookie_session` generates and hashes the token, then calls the collection.
- [`db/cookie_session_collection.py`](../../backend/container/src/codekids_crm_backend/cookie_session/db/cookie_session_collection.py): `CookieSessionCollection.add_cookie_session_doc` inserts the document.

## Example: mapping handler errors in a router

```python
@google_login_router.post(GOOGLE_LOGIN_PATH)
def google_login(glr: GoogleLoginRequest) -> Response:
    try:
        result = GoogleLoginHandler.login_with_google(glr["id_token"])
    except InvalidGoogleTokenError as exc:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "invalid google token") from exc
    except UserNotFoundError as exc:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "this email has not been registered by an admin") from exc
    ...
```

## Style notes

- Use `TypedDict` for request bodies, responses, and Mongo documents.
- Use `str` `Enum`s for fixed values (`Role`, `UserStatus`, `Permission`).
- Store times as UTC: `datetime.now(timezone.utc)`.
- Normalize emails (strip + lowercase) before saving or looking them up.
