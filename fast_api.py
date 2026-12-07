from fastapi import FastAPI
from pydantic import BaseModel

students = [{"name":"jonathan","id":1,"city":"haifa","age":23},

{"name":"motdi","id":2,"city":"ramat gan","age":30},

{"name":"gad","id":3,"city":"beer sheva","age":56},

{"name":"david","id":4,"city":"jerusalem","age":22},

{"name":"aaron","id":5,"city":"jerusalem",'age':25}
]

class Student(BaseModel):
    name:str
    age:int
    city:str



app = FastAPI()

@app.get("/students/{student_id}")
def by_id(student_id:int):
    student = [s for s in students if s["id"] == student_id]
    if student != []:
        return student
    return {404:"students not found"}

@app.get("/students")
def by_city(city = None):
    if not city:
        return students
    student = [s for s in students if s["id"] == city]
    if student != []:
        return student
    return {404:"students not found"}

@app.post("/new/student")
def add_student(new:Student):
    if new.age < 16:
        raise ValueError("age must be bigger tha 16")
    
    new = {"id":len(students) +1,**new.model_dump()}
    students.append(new)
    return new

@app.get("/statistics")
def get_statistics():
    n =  len(students)
    avg = sum(students,key = lambda k: k["age"]) /n
    return {"number students": n, "average age":avg}




###4
#1
# 400 אומר שיש שגיאה בצד של הלקוח שהבקשה לא יכול הלהתקיים 422 זה בקשה של הלקוח שהיא תקינה אבל השרת מצפהלקלב משהו אחר אז הוא מןציא שגיאה
#2
#422
#201
#400
