from fastapi import FastAPI

app = FastAPI()

qoutes =[{"ian fleming": "you inly live once"},{"suzan collins":"are you coming to the tree"},{"jk rowling":"harry potter"}]


@app.get("/")
def home():
    return {"home":"welcom yo qoutes api"}


@app.get("/qoutes")
def qoute():
    return qoutes

@app.get("/oqutes/count")
def get_number():
    return {"number of qoutes": len(qoutes)}




#5
#1
# זה מראה את המבנהשל כל בקדה כולל endpoint עם כתובת url ומראה גם את התשובה שהשרת מחזיר ובאיזה פורמט
#2
#נכנסים אל הroute כותבים try it ומכניסים את הקלט הרצוי למטה יש את התשובה של השרת