from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import (
    GenerateRequest,
    GenerateResponse,
    FactCheckRequest,
    FeedbackRequest,
)

from app.event_analyzer import analyzer
from app.topic_generator import generate_starters
from app.fact_checker import fact_check
from app.storage import (
    save_history,
    get_history,
    save_feedback,
)

app = FastAPI(
    title="Personalized Networking Assistant",
    version="1.0.0",
    description="AI-powered networking assistant using Gemini and Wikipedia"
)

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Personalized Networking Assistant",
        "status": "running"
    }


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest):

    themes = analyzer(request.event_description)

    starters = generate_starters(
        request.event_description,
        request.user_interests,
        themes
    )

    save_history({
        "event_description": request.event_description,
        "user_interests": request.user_interests,
        "themes": themes,
        "conversation_starters": starters
    })

    return {
        "themes": themes,
        "conversation_starters": starters
    }


@app.post("/fact-check")
def verify(request: FactCheckRequest):
    return fact_check(request.topic)


@app.get("/history")
def history():
    return get_history()


@app.post("/feedback")
def feedback(request: FeedbackRequest):

    save_feedback(request.dict())

    return {
        "message": "Feedback saved successfully."
    }
