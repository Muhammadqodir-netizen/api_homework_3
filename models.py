from typing import Optional

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Course(Base):
    __tablename__ = 'courses'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)

    students: Mapped[list["Student"]] = relationship("Student", back_populates="course")

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"Course: Pk: {self.id}. Title: {self.title}"


class Student(Base):
    __tablename__ = 'students'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)

    course_id: Mapped[int] = mapped_column(ForeignKey('courses.id'))

    course: Mapped["Course"] = relationship("Course", back_populates="students")

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Student: Pk: {self.id}. Name: {self.name}"