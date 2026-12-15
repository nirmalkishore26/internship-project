from fastapi import FastAPI
from routers import health, students, chat, items

app = FastAPI(
    title="Day 12 FastAPI Project",
    description="Student Management API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Hello World! Welcome to FastAPI"
    }

app.include_router(health.router)
app.include_router(students.router)
app.include_router(chat.router)
app.include_router(items.router)