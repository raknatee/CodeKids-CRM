# Testing

## Rules

- **Do not** write tests for `*_router.py`, either unit or integration.
- **Do** test handlers and the layers below them: collections and `pkg` utilities.
- Assert on return values and on the custom exceptions that handlers raise.

## Why

Routers only translate HTTP to handler calls and exceptions to status codes. The rules live in handlers, so that is where tests catch real bugs.

## Example

```python
import pytest
from codekids_crm_backend.app_user.app_user_handler import (
    AppUserHandler, UserEmailAlreadyExistsError,
)

def test_create_user_rejects_duplicate_email():
    AppUserHandler.create_user("A", ["a@example.com"])
    with pytest.raises(UserEmailAlreadyExistsError):
        AppUserHandler.create_user("B", ["A@example.com"])   # emails are normalized
```

## Current state

`backend/container/tests/` exists but has no tests yet, and `pytest` is not yet in the backend's dev dependencies. Add it with:

```bash
cd backend/container
pdm add -dG dev pytest
```

Handler and collection tests need MongoDB. Run them inside the backend container (`pdm run python ci.py dev use ...` or VS Code attach) against a test database, not the dev data.
