
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .gemini_agent import ask_gemini


# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="VoiceOps Saathi")


# User question format
class ChatRequest(BaseModel):
    message: str


# Chat API
@app.post("/chat")
def chat(request: ChatRequest):

    question = request.message.strip()

    if not question:
        return {"reply": "Please enter a question."}

    try:
        answer = ask_gemini(question)

        return {
            "reply": answer
        }

    except Exception as error:

        print("Gemini Error:", error)

        return {
            "reply": "Sorry, AI is temporarily unavailable. Please try again."
        }


# Open frontend website
app.mount(
    "/",
    StaticFiles(directory=FRONTEND_DIR, html=True),
    name="frontend"
)
