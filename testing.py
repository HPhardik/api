from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "hardik", "age": 25},
    2: {"name": "parmar", "age": 20},
    3: {"name": "jay", "age": 35},
}

class User(BaseModel):
    name:str
    age:int
@app.put("/user/db/{user_id}")
def user_update(user_id:int, user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        return {"message": "user id updated", "user": user_db[user_id]}
    else:
        return {"message": "user not found"}
    
@app.delete("/user/db/delete/{user_id}")
def user_delete(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "user id deleted"}
    else:
        return {"message": "user not found"}

print(user_db)