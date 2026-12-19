from __future__ import annotations

from codekids_crm_backend.app_user.app_user_handler import AppUserHandler, PublicUser
from codekids_crm_backend.app_user.db.user_schema import Role

class DevToolHandler:
    
    @staticmethod
    def create_demo_user(email: str)->PublicUser:
        created_user = AppUserHandler.create_user(
            "demo",
            [email],
            Role.ADMIN
        )
        return created_user
        
        