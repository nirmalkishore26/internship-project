from fastapi import FastAPI
from pydantic import BaseModel
from security import hash_password

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Day 16 API is running"}
class UserRegister(BaseModel):
    username: str
    password: str
@app.post("/register")
def register(user: UserRegister):
    hashed = hash_password(user.password)

    return {
        "username": user.username,
        "hashed_password": hashed
    }    