from __future__ import annotations
from typing import TypedDict

from fastapi import APIRouter

from codekids_crm_backend.app_user.app_user_handler import PublicUser
from codekids_crm_backend.core.app_setting import BASE_PATH
from codekids_crm_backend.dev_tools.dev_tool_handler import DevToolHandler

dev_tool_router = APIRouter()

class AddDemoUserRequest(TypedDict):
    email: str

@dev_tool_router.post(f"{BASE_PATH}/dev_tool/add_demo_user")
def add_demo_user(params: AddDemoUserRequest)->PublicUser:
    return DevToolHandler.create_demo_user(params['email'])
    