from __future__ import annotations

from codekids_crm_backend.app_user.app_user_handler import AppUserHandler, PublicUser, UserNotFoundError
from codekids_crm_backend.app_user.db.user_collection import UserCollection
from codekids_crm_backend.app_user.db.user_schema import Role
from codekids_crm_backend.cookie_session.cookie_session_handler import CookieSessionHandler

class DevToolHandler:
    
    @staticmethod
    def create_demo_user(email: str)->PublicUser:
        created_user = AppUserHandler.create_user(
            "demo",
            [email],
            Role.ADMIN
        )
        return created_user
        
    @staticmethod
    def create_login_session(email: str)->str:
        user = UserCollection.get_user_doc_by_email(email)
        if user is None:
            raise UserNotFoundError()
        c = CookieSessionHandler.create_cookie_session(user['user_id'])
        return c['session_id']
        
        
