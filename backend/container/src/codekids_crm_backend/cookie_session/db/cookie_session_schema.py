from datetime import datetime
from typing import TypedDict


class CookieSessionSchema(TypedDict):
    hashed_session_id: str
    user_id: str
    created_time: datetime