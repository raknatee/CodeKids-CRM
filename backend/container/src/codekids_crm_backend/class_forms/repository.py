from datetime import datetime, timezone
import uuid

from pymongo.collection import Collection
from pymongo.database import Database

from codekids_crm_backend.class_forms.schemas import (
    ClassFormCreate,
    ClassFormOut,
    ClassFormReplace,
)

COLLECTION_NAME = "class_forms"
_EXCLUDE_ID = {"_id": 0}  # ทิ้ง _id ของ mongo ไม่ส่งไปกับ response

class ClassFormNotFoundError(Exception):
    pass

class ClassFormRepository:
    def __init__(self, db: Database) -> None:
        self._db = db
        self._collection: Collection = db[COLLECTION_NAME]

    def create(self, payload: ClassFormCreate) -> ClassFormOut:
        now = datetime.now(timezone.utc)
        doc: ClassFormOut = {
            **payload,
            "class_form_id": str(uuid.uuid4()),
            "updated_at": now,
        }
        self._collection.insert_one(dict(doc))
        return doc

    def get_by_class_form_id(self, class_form_id: str) -> ClassFormOut:
        doc = self._collection.find_one(
            {"class_form_id": class_form_id}, projection=_EXCLUDE_ID
        )
        if doc is None:
            raise ClassFormNotFoundError(
                f"class form class_form_id={class_form_id} not found"
            )
        return doc

    def replace(self, class_form_id: str, payload: ClassFormReplace) -> ClassFormOut:
        update_fields: dict = {**payload, "updated_at": datetime.now(timezone.utc)}

        doc = self._collection.find_one_and_update(
            {"class_form_id": class_form_id},
            {"$set": update_fields},
            projection=_EXCLUDE_ID,
            return_document=True,
        )
        if doc is None:
            raise ClassFormNotFoundError(
                f"class form class_form_id={class_form_id} not found"
            )
        return doc

    def delete(self, class_form_id: str) -> None:
        result = self._collection.delete_one({"class_form_id": class_form_id})
        if result.deleted_count == 0:
            raise ClassFormNotFoundError(
                f"class form class_form_id={class_form_id} not found"
            )

    def list(
        self,
        skip: int = 0,
        limit: int = 20,
        student_id: str | None = None,
        teacher_id: str | None = None,
        class_id: str | None = None,
    ) -> tuple[int, list[ClassFormOut]]:
        """Pagination list กรองด้วย student_id / teacher_id / class_id
        (ดูประวัติการเรียนของนักเรียน, งานสอนของคุณครู หรือทุกครั้งของคลาสนั้น)"""
        query: dict = {}
        if student_id:
            query["student_id"] = student_id
        if teacher_id:
            query["teacher_id"] = teacher_id
        if class_id:
            query["class_id"] = class_id

        total = self._collection.count_documents(query)
        cursor = (
            self._collection.find(query, projection=_EXCLUDE_ID)
            .skip(skip)
            .limit(limit)
            .sort("payment_date", 1)
        )
        return total, list(cursor)
