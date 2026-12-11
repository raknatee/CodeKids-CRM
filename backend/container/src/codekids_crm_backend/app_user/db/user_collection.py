from pymongo import ReturnDocument
from pymongo.collection import Collection

from codekids_crm_backend.app_user.db.user_schema import UserSchema, UserStatus
from codekids_crm_backend.core.db import get_database

_EXCLUDE_ID = {"_id": 0}


class UserCollection:

    @staticmethod
    def get_collection() -> Collection[UserSchema]:
        return get_database()["app_user"]

    @staticmethod
    def add_user_doc(user: UserSchema) -> bool:
        # insert_one adds "_id" to the dict it is given, so pass a copy
        UserCollection.get_collection().insert_one(user)
        return True

    @staticmethod
    def get_user_doc_by_user_id(user_id: str) -> UserSchema | None:
        return UserCollection.get_collection().find_one(
            {"user_id": user_id}, projection=_EXCLUDE_ID
        )

    @staticmethod
    def get_user_doc_by_email(email: str) -> UserSchema | None:
        # matches when email is one of the user's emails
        return UserCollection.get_collection().find_one(
            {"emails": email}, projection=_EXCLUDE_ID
        )

    @staticmethod
    def count_user_docs() -> int:
        return UserCollection.get_collection().count_documents({})

    @staticmethod
    def list_user_docs(skip: int = 0, limit: int = 20) -> list[UserSchema]:
        cursor = (
            UserCollection.get_collection()
            .find({}, projection=_EXCLUDE_ID)
            .sort("created_time", 1)
            .skip(skip)
            .limit(limit)
        )
        return list(cursor)

    @staticmethod
    def _update_user_doc(user_id: str, fields: dict) -> UserSchema | None:
        return UserCollection.get_collection().find_one_and_update(
            {"user_id": user_id},
            {"$set": fields},
            projection=_EXCLUDE_ID,
            return_document=ReturnDocument.AFTER,
        )

    @staticmethod
    def update_user_status(user_id: str, status: UserStatus) -> UserSchema | None:
        return UserCollection._update_user_doc(user_id, {"status": status})

    @staticmethod
    def delete_user_doc(user_id: str) -> bool:
        result = UserCollection.get_collection().delete_one({"user_id": user_id})
        return result.deleted_count > 0
