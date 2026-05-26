from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()
FILE_NAME = "courses.json"

class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.get("/courses")
def get_courses():
    return load_data()

@app.post("/courses")
def add_course(course: Course):
    data = load_data()
    data.append(course.model_dump()) 
    save_data(data)
    
    return {"message": "새로운 과목이 성공적으로 추가되었습니다."}