from fastapi import FastAPI
from fastapi.requests import Request
from pydantic import BaseModel
from data import users

app = FastAPI()


@app.middleware("http")
async def demo_mw(request: Request, call_next):
    print("Middleware, Before request")
    response = await call_next(request)  # Pass request to the next process
    print("Middleware, After response")
    return response

class User(BaseModel):
    name : str
    user_id : int
    city:str


@app.get("/")
def welocme():
    return "welcome to students api"



@app.get("/user/id")
def get_user(user_id:int):
    user = [user for user in users if user["id"] == user_id]
    return user

@app.get("/users/city")
def get_by_city(city:str):
    user = [user for user in users if user["city"] == city]
    return user

@app.delete("/delete/{name}")
def delete_greet(name):
    for n in names:
        if n["name"] == name:
            names.remove(n)
            return {"status":"name deleted"}
    return {"ststus":"not found"}

@app.post("/add_name/name")
def add_greet(user:User):
    users.append(user)
    return {"user added succesfully"}

@app.put("/change/{name}/{new}")
def update_greet(name,new):
    for n in names:
        if n["name"] == name:
            n["name"] == new
            return {"result":"name updated"}
    return{"ststus":"not found"}