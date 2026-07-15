from database import Base
from sqlalchemy import Column, ForeignKey, Integer
from sqlalchemy.orm import relationship

class EnrollmentModel(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key = True)
    student_id  = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    students = relationship("StudentModel", back_populates = "enrollment")
    courses = relationship("CourseModel", back_populates = "enrollment")
