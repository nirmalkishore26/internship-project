
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat", tags=["Chatbot"])
def chat(request: ChatRequest):

    message = request.message.lower()

    if "hello" in message or "hi" in message:
        reply = "Hello! How can I help you?"

    elif "name" in message:
        reply = "I am a FastAPI rule-based chatbot."

    elif "python" in message:
        reply = "Python is a popular programming language."

    elif "fastapi" in message:
        reply = "FastAPI is a modern framework for building APIs."

    elif "bye" in message:
        reply = "Goodbye! Have a nice day."

    else:
        reply = "Sorry, I don't understand. Please try another question."

    return {
        "user_message": request.message,
        "bot_reply": reply
    }
