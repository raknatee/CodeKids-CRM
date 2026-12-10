from datetime import datetime
from typing import NotRequired, TypedDict

from .model import Score

class ClassFormCreate(TypedDict):
    """Payload POST class form (คุณครูกรอกหลังจบคลาส 1 ครั้ง ต่อนักเรียน 1 คน)
    field ตรงกับหน้า class-form ใน frontend: teaching details / student feedback / self feedback"""

    # --- Teaching details ---
    teacher_name: str
    teacher_id: str
    course: str
    class_id: str
    session_number: int
    student_name: str
    student_id: str
    payment_date: datetime

    # --- Student feedback ---
    student_engagement_score: Score
    learnings: str
    portfolio_link: NotRequired[str | None]

    # --- Self feedback (feed forward ตนเอง) ---
    self_engagement_score: Score

class ClassFormReplace(ClassFormCreate):
    """ใช้กับ PUT (แทนที่ข้อมูลทั้งก้อน)"""

class ClassFormOut(ClassFormCreate):
    """รูปแบบที่ตอบกลับ client และเก็บลง Mongo"""

    class_form_id: str
    updated_at: datetime

class ClassFormListOut(TypedDict):
    """Pagination response สำหรับ endpoint list"""

    total: int
    items: list[ClassFormOut]
