from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class StudentModel(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key = True)
    full_name = Column(String(100), nullable = False)
    email = Column(String(100), nullable = False)
    enrollment = relationship("EnrollmentModel", back_populates = "students")
    courses = relationship("CourseModel", secondary = "enrollments", back_populates = "students")
