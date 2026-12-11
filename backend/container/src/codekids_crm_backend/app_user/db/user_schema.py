from __future__ import annotations
from datetime import datetime
from enum import Enum
from typing import TypedDict





class UserSchema(TypedDict):
    user_id: str
    display_name: str
    emails: list[str]
    protected_password: str|None
    role: Role
    permissions: list[Permission]
    status: UserStatus
    created_time: datetime
    
class Role(str, Enum):
    USER = "USER"
    ADMIN = "ADMIN"


class Permission(str, Enum):
    MOCK = "MOCK"


class UserStatus(str, Enum):
    ACTIVATE = "ACTIVATE"
    DEACTIVATE = "DEACTIVATE"