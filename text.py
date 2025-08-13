from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/hardik")
def add(a:int,b:int):
    return a+b

class submodel(BaseModel):
    a: int
    b: int

@app.post("/sub")
def sub(a:int,b:int):
    return a-b

@app.post("/subreact")
def sub_num(model: submodel):
    return sub(model.a, model.b)

print(add(1,2))