
from fastapi import APIRouter
from schemas import ChatRequest, ChatResponse
from fastapi import APIRouter, Depends
from dependencies import verify_api_key

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

chat_sessions = {}


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):

    session_id = request.session_id
    message = request.message

    if session_id not in chat_sessions:
        chat_sessions[session_id] = []

    reply = "Hello! Welcome to our chatbot."

    chat_sessions[session_id].append(message)
    chat_sessions[session_id].append(reply)

    return {
        "reply": reply,
        "history": chat_sessions[session_id]
    }


@router.get("/history/{session_id}")
def get_history(
    session_id: str,
    api_key: str = Depends(verify_api_key)
):

    if session_id not in chat_sessions:
        return {"message": "Session not found"}

    return {
        "session_id": session_id,
        "history": chat_sessions[session_id]
    }


@router.delete("/history/{session_id}")
def delete_history(
    session_id: str,
    api_key: str = Depends(verify_api_key)
):

    if session_id not in chat_sessions:
        return {"message": "Session not found"}

    del chat_sessions[session_id]

    return {"message": "Chat history deleted successfully"}
