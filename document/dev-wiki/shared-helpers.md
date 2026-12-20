# Shared helpers

Before writing a new utility, check this page. If a helper here fits, use it.

## Backend

Paths are relative to `backend/container/src/codekids_crm_backend/`.

### `get_user_gate(request)`: require a logged-in user
`pkg/auth_helper/user_gate.py`

Reads the `session_id` cookie, looks up the session, and returns the `PublicUser`. Raises 401 if the cookie is missing or the session is unknown.

```python
from fastapi import Request
from codekids_crm_backend.pkg.auth_helper.user_gate import get_user_gate

@app_user_router.get(f"{BASE_PATH}/who_am_i")
def who_am_i_endpoint(request: Request) -> PublicUser:
    return get_user_gate(request)
```

### `api_key_gate(key)`: require the service API key
`pkg/auth_helper/api_key_auth.py`

For machine-to-machine endpoints. Compares the key in constant time against `/run/secrets/api_key.txt` and raises 401 if it does not match.

### `get_database()`: the Mongo database
`core/db.py`

Returns the shared `Database`. Call it inside a collection class; do not create your own `MongoClient`.

```python
@staticmethod
def get_collection() -> Collection[UserSchema]:
    return get_database()["app_user"]
```

### `load_secret(path)`: read a Docker secret
`pkg/secret_loader/__init__.py`

Reads and strips a file such as `/run/secrets/google_login.json`, caches the result, and raises `SecretNotFound` if the file is missing. Use this for new secrets instead of `_read_secret_file` in `core/config.py`.

### `hash_function(data)` / `hash_verify(a, b)`: hash and compare tokens
`pkg/crypto/hash_func.py`

- `hash_function` returns a SHA-256 hex digest. Hash session IDs and tokens before you store them.
- `hash_verify` compares in constant time. Use it instead of `==` for hashes and secrets.

### `CookieSessionHandler`: login sessions
`cookie_session/cookie_session_handler.py`

- `create_cookie_session(user_id)` creates a session and returns the raw `session_id` (for the cookie) and its hash.
- `get_user_id(session_id)` returns the user ID for a session, or `None`.

Do not query the `cookie_session` collection directly.

### `AppUserHandler`: users
`app_user/app_user_handler.py`

`create_user`, `get_user`, `list_users`, `activate_user`, `deactivate_user`, `delete_user`. All return `PublicUser` (no password field) and raise `UserNotFoundError`, `UserEmailAlreadyExistsError`, or `InvalidUserDataError`.

### `BASE_PATH` and `APPLICATION_MODE`
`core/app_setting.py`

- `BASE_PATH = "/api/backend"`: prefix for every route.
- `APPLICATION_MODE`: `"DEV"` or `"PROD"`, from the Dockerfile. Put dev-only endpoints in `dev_tools/`; `main.py` mounts them only in DEV.

## Frontend

Paths are relative to `frontend/container/src/`.

### `callAPI(path, method, payload, onSuccess, onFail)`
`pkg/apiHelper.ts`

Use this instead of calling `fetch` directly. It sends JSON, calls `onSuccess(json)` on HTTP 200, and calls `onFail()` otherwise. Pass `null` as the payload for requests without a body.

```ts
import { callAPI } from '../../pkg/apiHelper';

callAPI("/api/backend/who_am_i", "GET", null, (data) => {
  user.value = data
})
```

Only `GET` and `POST` are typed today. Add other methods to the `METHOD` type when you need them.
