import re
from transformers import pipeline

# =========================
# Lazy loading (light model)
# =========================
summarizer = None


def get_summarizer():
    global summarizer

    if summarizer is None:
        summarizer = pipeline(
            "summarization",
            model="sshleifer/distilbart-cnn-12-6"  # 🔥 lightweight model
        )

    return summarizer


# =========================
# TEXT CLEANING
# =========================
def clean_text(text: str) -> str:
    if not text:
        return ""

    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)

    return text.strip()


# =========================
# SUMMARIZATION FUNCTION
# =========================
def summarize_text(text: str) -> dict:
    try:
        if not text or len(text.split()) < 30:
            return {"summary": "No summary needed (content too short)"}

        text = clean_text(text)

        # 🔥 prevent memory crash
        text = " ".join(text.split()[:400])

        model = get_summarizer()

        result = model(
            text,
            max_length=120,
            min_length=30,
            do_sample=False
        )

        return {
            "summary": result[0]["summary_text"]
        }

    except Exception as e:
        return {
            "summary": f"Summarization error: {str(e)}"
        }