from __future__ import annotations

import hmac
from typing import Annotated, TypedDict

from fastapi import APIRouter, Cookie, Form, HTTPException, Request, status
from fastapi.responses import RedirectResponse

from codekids_crm_backend.app_user.app_user_handler import (
    UserDeactivatedError,
    UserNotFoundError,
)
from codekids_crm_backend.app_user.google_login_handler import (
    GoogleLoginHandler,
    InvalidGoogleTokenError,
    load_google_credential,
)

google_login_router = APIRouter()

GOOGLE_WEBHOOK_PATH = "/api/backend/google_login"

SESSION_COOKIE_NAME = "session_id"
SESSION_COOKIE_MAX_AGE = 60 * 60 * 24 * 7  # 7 days
LOGIN_SUCCESS_REDIRECT = "/"


class GGClientId(TypedDict):
    client_id: str

@google_login_router.get(GOOGLE_WEBHOOK_PATH)
def ask_for_client_id()->GGClientId:
    return {"client_id": load_google_credential()["client_id"]}


class GoogleLoginRequest(TypedDict):
    id_token: str

@google_login_router.post(f"{GOOGLE_WEBHOOK_PATH}")
def google_login(
    glr: GoogleLoginRequest,
) -> RedirectResponse:

    try:
        result = GoogleLoginHandler.login_with_google(glr["id_token"])
    except InvalidGoogleTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid google token"
        ) from exc
    except UserNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="this email has not been registered by an admin",
        ) from exc
    except UserDeactivatedError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="this account has been deactivated",
        ) from exc

    response = RedirectResponse(
        url=LOGIN_SUCCESS_REDIRECT, status_code=status.HTTP_303_SEE_OTHER
    )
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=result["session_id"],
        max_age=SESSION_COOKIE_MAX_AGE,
        path="/",
        httponly=True
    )
    return response
