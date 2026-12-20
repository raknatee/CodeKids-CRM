from __future__ import annotations

from datetime import datetime, timezone
from secrets import token_urlsafe
from typing import TypedDict

from codekids_crm_backend.cookie_session.db.cookie_session_collection import (
    CookieSessionCollection,
)
from codekids_crm_backend.pkg.crypto.hash_func import hash_function


class CookieSessionHandler:
    @staticmethod
    def create_cookie_session(user_id: str) -> ReturnedCookie:
        session_id = token_urlsafe(32)
        hashed_session_id = hash_function(session_id)

        CookieSessionCollection.add_cookie_session_doc({
            "hashed_session_id": hashed_session_id,
            "user_id": user_id,
            "created_time": datetime.now(timezone.utc)
        })
        return {
            "session_id": session_id,
            "hashed_session_id": hashed_session_id,
        }

    @staticmethod
    def get_user_id(session_id: str)->str|None:
        hashed_session_id = hash_function(session_id)
        return CookieSessionCollection.get_user_id(hashed_session_id)


class ReturnedCookie(TypedDict):
    session_id: str
    hashed_session_id: str
