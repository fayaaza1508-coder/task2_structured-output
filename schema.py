from pydantic import BaseModel, ConfigDict, Field


class StudentProfile(BaseModel):
    """The exact shape that every successful model response must follow."""

    model_config = ConfigDict(extra="forbid", strict=True)

    name: str = Field(min_length=1)
    age: int = Field(ge=1, le=100)
    course: str = Field(min_length=1)
    skills: list[str]
    is_student: bool
