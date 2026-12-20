# Recipes

## Add a new backend module

Example: a `course` module.

1. Create the folders:
   ```
   course/
   ├── __init__.py
   ├── course_router.py
   ├── course_handler.py
   └── db/
       ├── __init__.py
       ├── course_schema.py
       └── course_collection.py
   ```
2. **Schema**: a `TypedDict` for the Mongo document (`CourseSchema`).
3. **Collection**: a `CourseCollection` class with `get_collection()` returning `get_database()["course"]`, plus named persistence methods (`add_course_doc`, `get_course_doc_by_id`, ...). Exclude `_id` from reads.
4. **Handler**: a `CourseHandler` with the business rules, a base `CourseError`, and specific errors (`CourseNotFoundError`, ...). No FastAPI imports.
5. **Router**: a `course_router = APIRouter()`. Call gates, call the handler, map errors to `HTTPException`. Prefix paths with `BASE_PATH`.
6. Include the router in `main.py`.
7. Add handler and collection tests (see [Testing](testing.md)).
8. Add requests to a Bruno folder under `bruno/`.

## Add a logged-in-only endpoint

```python
from fastapi import APIRouter, HTTPException, Request, status
from codekids_crm_backend.core.app_setting import BASE_PATH
from codekids_crm_backend.pkg.auth_helper.user_gate import get_user_gate

course_router = APIRouter()

@course_router.get(f"{BASE_PATH}/course")
def get_course_endpoint(request: Request, course_id: str) -> PublicCourse:
    get_user_gate(request)
    try:
        return CourseHandler.get_course(course_id)
    except CourseNotFoundError as exc:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(exc)) from exc
```

## Add a dev-only helper endpoint

Add a method to `DevToolHandler` and a route to `dev_tool_router` in `dev_tools/`. It is mounted only when `APPLICATION_MODE=DEV`. Add a matching request in `bruno/CRM-dev-tools/`.

## Add a secret

1. Put the file in `secret/dev/`.
2. Declare it under `secrets:` in `_compose/dev/docker-compose.dev.all.yaml`.
3. Add it to the service's `secrets:` list (for example `backend/docker-compose.dev.yaml`).
4. Read it with `load_secret(Path("/run/secrets/<file>"))`.
5. Tell the team, since secrets are not committed.

## Add a frontend page

1. Create `pages/<name>/index.vue`.
2. Create `pages/<name>/<name>Router.ts` exporting a `RouteRecordRaw[]`.
3. Spread it into `routes` in `router.ts`.
4. Call the backend with `callAPI`.
