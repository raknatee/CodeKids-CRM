# Authentication

The CRM uses **Google Sign-In** to identify a person and a **cookie session** stored in MongoDB to keep them logged in. Only people an admin has already registered can log in.

## Login flow

```
Frontend /login                 Backend                              Google
──────────────                  ───────                              ──────
GET /api/backend/google_login ─► returns {client_id}
googleOneTap({clientId}) ─────────────────────────────────────────► user picks account
                         ◄──────────────────────────────────────── ID token (credential)
POST /api/backend/google_login {id_token}
                              ─► GoogleLoginHandler.login_with_google
                                   1. verify token with Google's keys
                                   2. require a verified email
                                   3. find user by email (UserCollection)
                                   4. require status ACTIVATE
                                   5. CookieSessionHandler.create_cookie_session
                         ◄──────── 200 + Set-Cookie: session_id (httpOnly, 7 days)
```

| Failure | Handler raises | Router returns |
|---|---|---|
| Bad or expired Google token, unverified email | `InvalidGoogleTokenError` | 401 |
| Email not registered | `UserNotFoundError` | 403 |
| User deactivated | `UserDeactivatedError` | 403 |

The login endpoint returns a plain 200, not a redirect. The frontend decides where to go next.

## Sessions

- The browser receives a random `session_id` in an httpOnly cookie.
- MongoDB stores only `hash_function(session_id)` in the `cookie_session` collection, so a database leak does not expose live sessions.
- Sessions do not expire on the server yet; the cookie expires after 7 days.
- There is no logout endpoint yet.

## Protecting an endpoint

Call `get_user_gate` first in the router:

```python
@my_router.get(f"{BASE_PATH}/something")
def something_endpoint(request: Request) -> SomethingOut:
    user = get_user_gate(request)          # 401 if not logged in
    return SomethingHandler.do_it(user["user_id"])
```

Check roles in the router after the gate (for example `if user["role"] != Role.ADMIN: raise HTTPException(403)`).

## Users and roles

- `Role`: `USER`, `ADMIN`
- `UserStatus`: `ACTIVATE`, `DEACTIVATE`
- `Permission`: placeholder (`MOCK`) for future fine-grained permissions
- A user can have several `emails`; login matches any of them.

There is no admin UI or endpoint for registering users yet. In development, use the `dev_tool/add_demo_user` endpoint (see [Getting started](getting-started.md#4-log-in-during-development)).

## Leftovers from the old JWT auth

The old `auth/` and `users/` modules were removed. These still reference JWT and can be cleaned up:

- `core/config.py`: `jwt_secret`, `jwt_expire_minutes`
- Compose files: the `jwt_secret.txt` secret
- `backend/container/pyproject.toml`: the `PyJWT` dependency
