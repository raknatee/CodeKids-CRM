from __future__ import annotations
from typing import TypedDict

from fastapi import APIRouter, Response

from codekids_crm_backend.app_user.app_user_handler import PublicUser
from codekids_crm_backend.core.app_setting import BASE_PATH
from codekids_crm_backend.dev_tools.dev_tool_handler import DevToolHandler

DEV_TOOL_BASE_PATH = f"{BASE_PATH}/dev_tool"

dev_tool_router = APIRouter()

class AddDemoUserRequest(TypedDict):
    email: str

@dev_tool_router.post(f"{DEV_TOOL_BASE_PATH}/add_demo_user")
def add_demo_user(params: AddDemoUserRequest)->PublicUser:
    return DevToolHandler.create_demo_user(params['email'])
    
class ForceLoginRequest(TypedDict):
    email: str
    
@dev_tool_router.post(f"{DEV_TOOL_BASE_PATH}/force_login")
def force_login(params: ForceLoginRequest)->Response:
    session_id = DevToolHandler.create_login_session(params['email'])
    resp = Response()
    resp.set_cookie('session_id', session_id)
    return resp