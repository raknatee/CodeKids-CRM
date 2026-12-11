from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import TypedDict

from codekids_crm_backend.app_user.db.user_collection import UserCollection
from codekids_crm_backend.app_user.db.user_schema import (
    Permission,
    Role,
    UserSchema,
    UserStatus,
)


class AppUserError(Exception):
    pass


class UserNotFoundError(AppUserError):
    pass


class UserEmailAlreadyExistsError(AppUserError):
    pass


class InvalidUserDataError(AppUserError):
    pass


class InvalidCredentialsError(AppUserError):
    pass


class UserDeactivatedError(AppUserError):
    pass


class AppUserHandler:
    @staticmethod
    def create_user(
        display_name: str,
        emails: list[str],
        role: Role = Role.USER,
        permissions: list[Permission] | None = None,
    ) -> PublicUser:
        normalized_emails = _normalize_emails(emails)
        if not normalized_emails:
            raise InvalidUserDataError("user must have at least one email")
  
        for email in normalized_emails:
            if UserCollection.get_user_doc_by_email(email) is not None:
                raise UserEmailAlreadyExistsError(f"email={email} already exists")

        user: UserSchema = {
            "user_id": str(uuid.uuid4()),
            "display_name": display_name.strip(),
            "emails": normalized_emails,
            "protected_password": None,
            "role": role,
            "permissions": permissions or [],
            "status": UserStatus.ACTIVATE,
            "created_time": datetime.now(timezone.utc),
        }
        UserCollection.add_user_doc(user)
        return _to_public_user(user)

    @staticmethod
    def get_user(user_id: str) -> PublicUser:
        return _to_public_user(_get_user_doc(user_id))

    @staticmethod
    def list_users(skip: int = 0, limit: int = 20) -> PublicUserList:
        return {
            "total": UserCollection.count_user_docs(),
            "items": [
                _to_public_user(user)
                for user in UserCollection.list_user_docs(skip=skip, limit=limit)
            ],
        }


    @staticmethod
    def activate_user(user_id: str) -> PublicUser:
        return _set_status(user_id, UserStatus.ACTIVATE)

    @staticmethod
    def deactivate_user(user_id: str) -> PublicUser:
        return _set_status(user_id, UserStatus.DEACTIVATE)

    @staticmethod
    def delete_user(user_id: str) -> None:
        if not UserCollection.delete_user_doc(user_id):
            raise UserNotFoundError(f"user user_id={user_id} not found")


class PublicUser(TypedDict):
    """UserSchema without protected_password, safe to return to callers."""

    user_id: str
    display_name: str
    emails: list[str]
    role: Role
    permissions: list[Permission]
    status: UserStatus
    created_time: datetime


class PublicUserList(TypedDict):
    total: int
    items: list[PublicUser]


def _normalize_emails(emails: list[str]) -> list[str]:
    normalized: list[str] = []
    for email in emails:
        cleaned = email.strip().lower()
        if cleaned and cleaned not in normalized:
            normalized.append(cleaned)
    return normalized


def _get_user_doc(user_id: str) -> UserSchema:
    user = UserCollection.get_user_doc_by_user_id(user_id)
    if user is None:
        raise UserNotFoundError(f"user user_id={user_id} not found")
    return user


def _set_status(user_id: str, status: UserStatus) -> PublicUser:
    user = UserCollection.update_user_status(user_id, status)
    if user is None:
        raise UserNotFoundError(f"user user_id={user_id} not found")
    return _to_public_user(user)


def _to_public_user(user: UserSchema) -> PublicUser:
    return {
        "user_id": user["user_id"],
        "display_name": user["display_name"],
        "emails": user["emails"],
        "role": user["role"],
        "permissions": user["permissions"],
        "status": user["status"],
        "created_time": user["created_time"],
    }
