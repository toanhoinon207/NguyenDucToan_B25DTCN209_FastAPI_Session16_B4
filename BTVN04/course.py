from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class CourseModel(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key = True)
    name = Column(String(100), nullable = False)
    enrollment = relationship("EnrollmentModel", back_populates = "courses")
    students = relationship("StudentModel", secondary = "enrollments", back_populates = "courses")