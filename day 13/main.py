
from fastapi import FastAPI
from routers import chat, students
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(404)
async def not_found_handler(request: Request, exc):

    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": "Resource not found",
            "status_code": 404
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc):

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "status_code": 422,
            "errors": exc.errors()
        }
    )


app.include_router(chat.router)
app.include_router(students.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Day 13 FastAPI"
    }
