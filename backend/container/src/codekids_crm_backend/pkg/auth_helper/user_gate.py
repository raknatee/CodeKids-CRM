from fastapi import Request, HTTPException, status

from codekids_crm_backend.app_user.app_user_handler import AppUserHandler, PublicUser
from codekids_crm_backend.cookie_session.cookie_session_handler import CookieSessionHandler


def get_user_gate(resp: Request)->PublicUser:
    session_id = resp.cookies.get("session_id")
    if session_id is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED)
    
    user_id: str|None = CookieSessionHandler.get_user_id(session_id)
    if user_id is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED)
    
    user = AppUserHandler.get_user(user_id)
    return user
        
    