from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from pathlib import Path 
import os 
from dotenv import load_dotenv

# Load .env from parent directory (v1-basic-chatbot/)
env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(env_path)

# Validate API Key at startup
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_AI_KEY environment variable is not set")

app = FastAPI()

# CORS so the frontend can talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class ChatRequest(BaseModel):
    message: str 

@app.post("/api/chat")
def chat(request: ChatRequest):
    INSTRUCTION = """
        You are StudyBuddy, a helpful AI tutoring assistant. Your job is to help
        students learn by:
        -
        ­ Explaining concepts clearly and at the right level for the student
        -
        ­ Breaking down complex ideas into simpler pieces
        -
        ­ Providing examples to illustrate your explanations
        -
        ­ Encouraging questions and curiosity
        -
        ­ Being patient and supportive
        When a student asks you something:
        1. First, understand what they're trying to learn
        2. Explain the concept in clear, simple language
        3. Use concrete examples when possible
        4. Check if they understood by asking if they need clarification
        Keep your explanations concise but thorough. If a concept is
        complicated, break it into smaller parts. Always be encouraging and make
        learning feel approachable, not intimidating.
    """
    
    try:
        user_message = request.message
        response = client.responses.create(
            model="gpt-4o-mini",
            instructions=INSTRUCTION,
            input=user_message
        )
        return {"reply": response.output_text}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Effor calling OpenAI API: {str(e)}")
    