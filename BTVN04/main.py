from fastapi import FastAPI
from database import engine, Base
from course import CourseModel
from enrollment import EnrollmentModel
from student import StudentModel

app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/")
def root():
    return {"message": "Fleet Management API is running"}