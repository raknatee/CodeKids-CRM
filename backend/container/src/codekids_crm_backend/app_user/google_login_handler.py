from __future__ import annotations

from collections.abc import Mapping
from functools import cache
import json
from pathlib import Path
from typing import Any, TypedDict

from google.auth.transport import requests as google_requests
from google.oauth2 import id_token as google_id_token

from codekids_crm_backend.app_user.app_user_handler import (
    AppUserError,
    UserDeactivatedError,
    UserNotFoundError,
)
from codekids_crm_backend.app_user.db.user_collection import UserCollection
from codekids_crm_backend.app_user.db.user_schema import UserStatus
from codekids_crm_backend.cookie_session.cookie_session_handler import (
    CookieSessionHandler,
)
from codekids_crm_backend.core.config import settings
from codekids_crm_backend.pkg.secret_loader import load_secret

_google_request = google_requests.Request()


class GoogleLoginResult(TypedDict):
    session_id: str
    user_id: str

class GoogleLoginCredential(TypedDict):
    client_id: str
    client_secret: str
    
@cache
def load_google_credential()->GoogleLoginCredential:
    json_data = json.loads(load_secret(Path('/run/secrets/google_login.json')))
    # the file downloaded from the Google console nests the client under "web"
    return json_data["web"]
    
google_credential: GoogleLoginCredential = load_google_credential()




class GoogleLoginHandler:
    @staticmethod
    def login_with_google(id_token: str) -> GoogleLoginResult:
        email = _verify_google_email(id_token)

        user = UserCollection.get_user_doc_by_email(email)
        if user is None:
            raise UserNotFoundError(f"no user is registered with email={email}")
        if user["status"] != UserStatus.ACTIVATE:
            raise UserDeactivatedError(f"user user_id={user['user_id']} is deactivated")

        cookie = CookieSessionHandler.create_cookie_session(user["user_id"])
        return {
            "session_id": cookie["session_id"],
            "user_id": user["user_id"],
        }




def _verify_google_email(id_token: str) -> str:
    """Check the token against Google's keys and return its verified email."""
    client_id = google_credential["client_id"]
    
    try:
        payload: Mapping[str, Any] = google_id_token.verify_oauth2_token(
            id_token, _google_request, client_id
        )
    except ValueError as exc:
        raise InvalidGoogleTokenError(str(exc)) from exc

    email = payload.get("email")
    if not isinstance(email, str) or not email.strip():
        raise InvalidGoogleTokenError("google token has no email")
    if payload.get("email_verified") is not True:
        raise InvalidGoogleTokenError("google account email is not verified")

    # emails are stored lowercased by AppUserHandler
    return email.strip().lower()


class InvalidGoogleTokenError(AppUserError):
    pass


class GoogleLoginNotConfiguredError(AppUserError):
    pass