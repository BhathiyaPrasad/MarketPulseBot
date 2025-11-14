"""FastAPI server to expose the chatbot as a REST API."""
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from src.chatbot import EconNewsChatbot

app = FastAPI(title="Economic News Chatbot API")

# Enable CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize chatbot
bot = EconNewsChatbot()
try:
    article_count = bot.refresh()
    print(f"Initialized chatbot with {article_count} articles")
except Exception as e:
    print(f"Warning: Could not load initial articles: {e}")
    print("Chatbot will fetch articles dynamically based on user questions")


class QuestionRequest(BaseModel):
    question: str
    top_k: int = 3


class AnswerResponse(BaseModel):
    text: str
    sources: List[str]


@app.get("/")
def root():
    return {"message": "Economic News Chatbot API", "status": "running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    """Answer a question about economic news."""
    try:
        answer = bot.answer(request.question, top_k=request.top_k)
        return AnswerResponse(text=answer.text, sources=answer.sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/refresh")
def refresh_articles():
    """Refresh the article database."""
    try:
        count = bot.refresh()
        return {"message": f"Refreshed {count} articles", "count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

