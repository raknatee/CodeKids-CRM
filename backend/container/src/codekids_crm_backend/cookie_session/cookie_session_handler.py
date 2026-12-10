from __future__ import annotations

from typing import TypedDict


class CookieSessionHandler:
    
    @staticmethod
    def create_cookie_session(data: str)->ReturnedCookie:
        raise NotImplementedError
        
    
    
class ReturnedCookie(TypedDict):
    session_id: str
    hashed_session_id: str