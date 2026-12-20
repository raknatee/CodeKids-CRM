from __future__ import annotations

from fastapi import APIRouter, Request

from codekids_crm_backend.app_user.app_user_handler import PublicUser
from codekids_crm_backend.core.app_setting import BASE_PATH
from codekids_crm_backend.pkg.auth_helper.user_gate import get_user_gate


app_user_router = APIRouter()

@app_user_router.get(f"{BASE_PATH}/who_am_i")
def who_am_i_endpoint(resp: Request)->PublicUser:
    user = get_user_gate(resp)
    return user