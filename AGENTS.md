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
