from typing import Annotated

from pydantic import Field

# คะแนน 1-10 ตาม RatingScale ในหน้า class form (frontend)
Score = Annotated[int, Field(ge=1, le=10)]
