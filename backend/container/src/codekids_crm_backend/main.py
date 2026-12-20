from fastapi import FastAPI

from codekids_crm_backend.app_user.app_user_router import app_user_router
from codekids_crm_backend.cookie_session.db.cookie_session_collection import CookieSessionCollection
from codekids_crm_backend.core.app_setting import APPLICATION_MODE, BASE_PATH
from codekids_crm_backend.customers.routers import customer_router
from codekids_crm_backend.contact_sessions.routers import contact_session_router
from codekids_crm_backend.class_forms.routers import class_form_router
from codekids_crm_backend.app_user.google_login_router import google_login_router
from codekids_crm_backend.dev_tools.dev_tool_router import dev_tool_router


app = FastAPI(docs_url=BASE_PATH+'/docs',
              openapi_url=BASE_PATH+"openapi.json"
              )

app.include_router(customer_router)
app.include_router(contact_session_router)
app.include_router(class_form_router)
app.include_router(google_login_router)
app.include_router(app_user_router)

CookieSessionCollection.init_index()


if APPLICATION_MODE == "DEV":
    app.include_router(dev_tool_router)