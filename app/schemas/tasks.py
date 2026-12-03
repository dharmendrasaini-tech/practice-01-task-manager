from pydantic import BaseModel, StringConstraints, field_validator
from typing import Annotated, Literal

class TaskCreate(BaseModel):
    title: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]
    description: str | None=None


class TaskUpdate(BaseModel):
    title: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] | None=None
    description: str | None=None
    status: Literal["pending", "completed"] | None=None

    @field_validator("title", "status")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")
        return value
    

class TaskResponse(BaseModel):
    id: int
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    description: str | None
    status: Literal["pending", "completed"]


