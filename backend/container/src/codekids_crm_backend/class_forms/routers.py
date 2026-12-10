from fastapi import APIRouter, Depends, HTTPException, Query, status

from codekids_crm_backend.core.app_setting import BASE_PATH
from codekids_crm_backend.core.db import get_database
from codekids_crm_backend.class_forms.repository import (
    ClassFormNotFoundError,
    ClassFormRepository,
)
from codekids_crm_backend.class_forms.schemas import (
    ClassFormCreate,
    ClassFormListOut,
    ClassFormOut,
    ClassFormReplace,
)

class_form_router = APIRouter()

class_form_basepath = f"{BASE_PATH}/class-form"


def get_repository() -> ClassFormRepository:
    return ClassFormRepository(get_database())


@class_form_router.get(f"{class_form_basepath}/list", response_model=ClassFormListOut)
def list_class_form_endpoint(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    student_id: str | None = Query(default=None),
    teacher_id: str | None = Query(default=None),
    class_id: str | None = Query(default=None),
    repo: ClassFormRepository = Depends(get_repository),
) -> dict:
    total, items = repo.list(
        skip=skip,
        limit=limit,
        student_id=student_id,
        teacher_id=teacher_id,
        class_id=class_id,
    )
    return {"total": total, "items": items}


@class_form_router.get(class_form_basepath, response_model=ClassFormOut)
def get_class_form_endpoint(
    class_form_id: str,
    repo: ClassFormRepository = Depends(get_repository),
) -> ClassFormOut:
    try:
        return repo.get_by_class_form_id(class_form_id)
    except ClassFormNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc


@class_form_router.post(
    class_form_basepath,
    response_model=ClassFormOut,
    status_code=status.HTTP_201_CREATED,
)
def add_class_form_endpoint(
    new_class_form: ClassFormCreate,
    repo: ClassFormRepository = Depends(get_repository),
) -> ClassFormOut:
    return repo.create(new_class_form)


@class_form_router.put(class_form_basepath, response_model=ClassFormOut)
def edit_class_form_endpoint(
    class_form_id: str,
    class_form: ClassFormReplace,
    repo: ClassFormRepository = Depends(get_repository),
) -> ClassFormOut:
    try:
        return repo.replace(class_form_id, class_form)
    except ClassFormNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc


@class_form_router.delete(class_form_basepath, status_code=status.HTTP_204_NO_CONTENT)
def delete_class_form_endpoint(
    class_form_id: str,
    repo: ClassFormRepository = Depends(get_repository),
) -> None:
    try:
        repo.delete(class_form_id)
    except ClassFormNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc
