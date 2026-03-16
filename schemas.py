from typing import Annotated, Optional
from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    title: Annotated[str, Field(max_length=255)]
    description: Optional[str] = None


class CourseResponse(CourseCreate):
    id: int

    class Config:
        from_attributes = True


class StudentCreate(BaseModel):
    name: Annotated[str, Field(max_length=100)]
    email: Annotated[str, Field(max_length=100)]
    course_id: int


class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True