from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from app.services.summarization_service import summarize_text
from app.services.translation_service import translate_text
from app.services.recommendation_service import recommend_articles
from app.services.fake_news_service import detect_fake_news

app = FastAPI()

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Request Models
# -------------------------

class NewsRequest(BaseModel):
    content: str


class TranslationRequest(BaseModel):
    text: str
    targetLang: str


class RecommendRequest(BaseModel):
    content: str

class FakeNewsRequest(BaseModel):
    text: str

# -------------------------
# Routes
# -------------------------

@app.post("/summarize")
def summarize_news(request: NewsRequest):
    result = summarize_text(request.content)
    return {"summary": result}


@app.post("/translate")
def translate_news(request: TranslationRequest):
    result = translate_text(request.text, request.targetLang)

    return {
        "original": request.text,
        "translated": result,
        "targetLang": request.targetLang
    }


@app.post("/recommend")
def recommend(request: RecommendRequest):
    result = recommend_articles(request.content)
    return result

@app.post("/detect-fake-news")
def fake_news(request: FakeNewsRequest):
    result = detect_fake_news(request.text)
    return result

@app.get("/")
def home():
    return {"status": "AI News API is running"}